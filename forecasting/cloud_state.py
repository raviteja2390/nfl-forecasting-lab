"""Transfer checked, compressed research state to a dedicated Git branch."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil

ROOT=Path(__file__).resolve().parent.parent
PREFIXES=('forecasting/data/feeds/','forecasting/data/snapshots/','forecasting/live/')
MAX_FILE_BYTES=30_000_000
# Bound writes by this collection, so yesterday's archive cannot block today's save.
MAX_UPDATE_BYTES=100_000_000
WARN_COMPRESSED_BYTES=400_000_000


def safe_path(name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or str(p)!=name or not name.startswith(PREFIXES) or any(part.startswith('.') for part in p.parts):
        raise ValueError('Unsafe state path')
    return name


def mutable(name):
    return name.startswith('forecasting/live/reports/') or name in ('forecasting/live/operations/status.json','forecasting/live/operations/health.json')


def manifest(state):
    p=state/'manifest.json'
    if not p.exists(): raise ValueError('Cloud state manifest missing; never reset to an empty archive')
    value=json.loads(p.read_text())
    if value.get('schemaVersion')!=1 or not isinstance(value.get('files'),dict): raise ValueError('Invalid state manifest')
    return value


def checked_destination(root,name):
    destination=root/name
    if not destination.resolve().is_relative_to(root.resolve()): raise ValueError('State path escapes destination')
    if destination.is_symlink(): raise ValueError('State destination is a symlink')
    return destination


def restore(state,root=ROOT):
    index=manifest(state)
    for name,record in index['files'].items():
        safe_path(name)
        if type(record.get('bytes')) is not int or not 0<=record['bytes']<=MAX_FILE_BYTES: raise ValueError('Invalid state payload size')
        packed=checked_destination(state,'files/'+name+'.gz')
        with gzip.open(packed,'rb') as handle: body=handle.read(MAX_FILE_BYTES+1)
        if len(body)!=record['bytes'] or hashlib.sha256(body).hexdigest()!=record['sha256']: raise ValueError('Cloud state checksum mismatch: '+name)
        target=checked_destination(root,name)
        if target.exists() and not mutable(name) and target.read_bytes()!=body: raise ValueError('Immutable local evidence disagrees with cloud: '+name)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(body)
    return {'restoredFiles':len(index['files'])}


def save(state,root=ROOT):
    state.mkdir(parents=True,exist_ok=True)
    previous=manifest(state)['files'] if (state/'manifest.json').exists() else {}
    files={}; packed_bytes=0
    pending = {}
    update_bytes = 0
    for prefix in PREFIXES:
        for path in sorted((root/prefix).rglob('*')):
            if not path.is_file(): continue
            name=path.relative_to(root).as_posix()
            if any(part.startswith('.') or part=='__pycache__' for part in path.relative_to(root).parts): continue
            safe_path(name)
            if path.is_symlink(): raise ValueError('Symlinks cannot enter cloud state')
            body=path.read_bytes()
            if len(body)>MAX_FILE_BYTES: raise ValueError('Oversized state file')
            record={'sha256':hashlib.sha256(body).hexdigest(),'bytes':len(body)}
            if name in previous and not mutable(name) and record!=previous[name]: raise ValueError('Immutable state changed: '+name)
            files[name]=record
            target=checked_destination(state,'files/'+name+'.gz')
            if previous.get(name) == record:
                packed_bytes += target.stat().st_size
                continue
            packed = gzip.compress(body, compresslevel=6, mtime=0)
            update_bytes += len(packed)
            if update_bytes > MAX_UPDATE_BYTES:
                raise ValueError(f'Cloud state update exceeded {MAX_UPDATE_BYTES} compressed bytes in one save. '
                                 'No payloads were written. Nothing may be pruned silently.')
            pending[target] = packed
            packed_bytes += len(packed)
    if not set(previous).issubset(files): raise ValueError('Refusing to discard previously archived files')
    # Validate the entire update before touching even the mutable reports in state.
    for target, packed in pending.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(packed)
    (state/'manifest.json').write_text(json.dumps({'schemaVersion':1,'files':files},sort_keys=True,indent=2)+'\n')
    for path in (root/'forecasting/live/reports').glob('*'):
        if path.is_file() and path.suffix in ('.md','.json'):
            target=state/'reports'/path.name; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(path,target)
    status=root/'forecasting/live/operations/status.json'
    if status.exists(): shutil.copyfile(status,state/'collector-status.json')
    storage={'compressedBytes':packed_bytes, 'fileCount':len(files),
             'warningBytes':WARN_COMPRESSED_BYTES,
             'updateBytes':update_bytes, 'updateFiles':len(pending),
             'updateLimitBytes':MAX_UPDATE_BYTES,
             'status':'warning' if packed_bytes>=WARN_COMPRESSED_BYTES else 'ok',
             'scope':'Compressed archive payloads only. The write limit applies to new and changed payloads per save. Git history is excluded.'}
    reports=state/'reports'; reports.mkdir(parents=True,exist_ok=True)
    (reports/'storage-health.json').write_text(json.dumps(storage,sort_keys=True,indent=2)+'\n')
    (reports/'storage-health.md').write_text(
        '# Archive storage capacity\n\n'
        f'Compressed working tree: {packed_bytes:,} bytes across {len(files):,} files.\n\n'
        f'Capacity warning at {WARN_COMPRESSED_BYTES:,} bytes. Status: {storage["status"]}.\n\n'
        f'This save wrote {update_bytes:,} compressed bytes across {len(pending):,} new or changed files. '
        f'The per-save limit is {MAX_UPDATE_BYTES:,} bytes.\n\n'
        'Totals exclude Git history. Keep all historical evidence and monitor checkout size and runner time.\n')
    if storage['status']=='warning':
        print(f'::warning::Archive size is {packed_bytes} compressed bytes. Monitor runner resources and plan migration.')
    (state/'README.md').write_text(
        '# NFL persistent research state\n\n'
        'The cloud collector maintains this public branch. Each forecast, receipt and raw file has a '
        'gzip payload and a SHA-256 checksum in the manifest. Do not edit or force-push this branch.\n\n'
        'See [reports](reports) and [collector status](collector-status.json) for current results. '
        'Code and operating instructions are on the main branch.\n\n'
        f'Capacity warnings begin at {WARN_COMPRESSED_BYTES:,} compressed bytes. '
        f'Each save may write up to {MAX_UPDATE_BYTES:,} compressed bytes of new or changed payloads. '
        'See [storage health](reports/storage-health.md). Git history consumes additional space. '
        'Keep an independent backup.\n')
    return {'files':len(files),'compressedBytes':packed_bytes,'updateBytes':update_bytes,'updateFiles':len(pending)}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=('save','restore')); p.add_argument('--state',type=Path,required=True); p.add_argument('--root',type=Path,default=ROOT)
    a=p.parse_args(); print(json.dumps((save if a.command=='save' else restore)(a.state,a.root)))
