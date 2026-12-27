import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import cloud_state


class CloudStateTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name); self.root=self.base/'source'; self.state=self.base/'state'
        self.name='forecasting/data/feeds/blobs/example'
        self.source=self.root/self.name; self.source.parent.mkdir(parents=True); self.source.write_bytes(b'original bytes')

    def test_roundtrip_and_deterministic_compression(self):
        cloud_state.save(self.state,self.root)
        packed=self.state/'files'/(self.name+'.gz'); first=packed.read_bytes()
        cloud_state.save(self.state,self.root); self.assertEqual(packed.read_bytes(),first)
        destination=self.base/'restored'; cloud_state.restore(self.state,destination)
        self.assertEqual((destination/self.name).read_bytes(),b'original bytes')

    def test_capacity_warning_preserves_roundtrip_and_reports_update(self):
        with patch.object(cloud_state, 'WARN_COMPRESSED_BYTES', 1):
            result=cloud_state.save(self.state,self.root)
        health=json.loads((self.state/'reports/storage-health.json').read_text())
        self.assertEqual(health['status'],'warning')
        self.assertEqual(health['compressedBytes'],result['compressedBytes'])
        self.assertEqual(health['updateBytes'],result['compressedBytes'])
        self.assertEqual(health['updateLimitBytes'],cloud_state.MAX_UPDATE_BYTES)
        self.assertEqual(health['updateFiles'],1)
        cloud_state.restore(self.state,self.base/'restored')
        self.assertEqual((self.base/'restored'/self.name).read_bytes(),self.source.read_bytes())

    def test_archive_larger_than_update_limit_accepts_new_forecasts(self):
        forecasts = self.root/'forecasting/live/forecasts'
        for model in ('outcome-logit-v1', 'player-form-v1', 'player-availability-v1'):
            folder = forecasts/model
            folder.mkdir(parents=True)
            (folder/'prior.json').write_text(json.dumps({'model':model, 'week':15}))
        cloud_state.save(self.state,self.root)
        before = cloud_state.manifest(self.state)['files']
        old_payloads = {p:p.read_bytes() for p in (self.state/'files').rglob('*.gz')}
        new = forecasts/'outcome-logit-v1/next.json'
        new.write_text('{"week":16}')
        limit = len(gzip.compress(new.read_bytes(), compresslevel=6, mtime=0))
        with patch.object(cloud_state, 'MAX_UPDATE_BYTES', limit):
            result = cloud_state.save(self.state,self.root)
            self.assertGreater(result['compressedBytes'],limit)
            self.assertEqual(result['updateBytes'],limit)
            self.assertEqual(result['updateFiles'],1)
            self.assertEqual(cloud_state.save(self.state,self.root)['updateBytes'],0)
        after = cloud_state.manifest(self.state)['files']
        self.assertEqual({key:after[key] for key in before},before)
        for path, payload in old_payloads.items():
            self.assertEqual(path.read_bytes(),payload)
        restored = self.base/'restored'
        cloud_state.restore(self.state,restored)
        for path in forecasts.rglob('*.json'):
            self.assertEqual(path.read_bytes(),(restored/path.relative_to(self.root)).read_bytes())

    def test_cumulative_update_limit_preserves_prior_reports_and_manifest(self):
        status = self.root/'forecasting/live/operations/status.json'
        status.parent.mkdir(parents=True)
        status.write_text('{"run":1}')
        cloud_state.save(self.state,self.root)
        def snapshot():
            return {p:p.read_bytes() for p in self.state.rglob('*') if p.is_file()}
        before = snapshot()
        status.write_text('{"run":2}')
        extra = self.source.parent/'new'
        extra.write_bytes(b'new evidence')
        limit = max(len(gzip.compress(p.read_bytes(),compresslevel=6,mtime=0)) for p in (status,extra))
        with patch.object(cloud_state,'MAX_UPDATE_BYTES',limit):
            with self.assertRaisesRegex(ValueError,'Nothing may be pruned'):
                cloud_state.save(self.state,self.root)
        self.assertEqual(snapshot(),before)
        cloud_state.restore(self.state,self.base/'restored')
        self.assertEqual((self.base/'restored'/status.relative_to(self.root)).read_text(),'{"run":1}')
        self.assertEqual(cloud_state.save(self.state,self.root)['updateFiles'],2)

    def test_individual_file_limit_still_applies(self):
        with patch.object(cloud_state,'MAX_FILE_BYTES',1):
            with self.assertRaisesRegex(ValueError,'Oversized state file'):
                cloud_state.save(self.state,self.root)
        self.assertFalse((self.state/'manifest.json').exists())

    def test_archive_corruption_is_rejected(self):
        cloud_state.save(self.state,self.root)
        (self.state/'files'/(self.name+'.gz')).write_bytes(gzip.compress(b'tampered'))
        with self.assertRaisesRegex(ValueError,'checksum'): cloud_state.restore(self.state,self.base/'restored')

    def test_immutable_change_and_disappearance_are_rejected(self):
        cloud_state.save(self.state,self.root)
        self.source.write_bytes(b'edited')
        with self.assertRaisesRegex(ValueError,'Immutable'): cloud_state.save(self.state,self.root)
        self.source.unlink()
        with self.assertRaisesRegex(ValueError,'discard'): cloud_state.save(self.state,self.root)

    def test_unsafe_paths_and_empty_archive_fail_closed(self):
        for name in ('../secret','/tmp/secret','forecasting/live/../secret','forecasting/live/.env','unrelated/path'):
            with self.assertRaises(ValueError): cloud_state.safe_path(name)
        with self.assertRaisesRegex(ValueError,'manifest missing'): cloud_state.restore(self.state,self.base/'restored')

    def test_existing_issued_forecast_cannot_be_replaced(self):
        cloud_state.save(self.state,self.root)
        dest=self.base/'restore'; target=dest/self.name; target.parent.mkdir(parents=True); target.write_bytes(b'conflict')
        with self.assertRaisesRegex(ValueError,'Immutable local'): cloud_state.restore(self.state,dest)

    def test_mutable_status_can_advance(self):
        status=self.root/'forecasting/live/operations/status.json'; status.parent.mkdir(parents=True); status.write_text('{"state":"running"}')
        cloud_state.save(self.state,self.root)
        status.write_text('{"state":"succeeded"}'); cloud_state.save(self.state,self.root)
        dest=self.base/'restore'; cloud_state.restore(self.state,dest)
        self.assertEqual(json.loads((dest/'forecasting/live/operations/status.json').read_text())['state'],'succeeded')


if __name__=='__main__': unittest.main()
