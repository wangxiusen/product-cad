"""Record or verify a version's local file hashes. Never overwrite an existing record."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def check(path, record):
    if path.name != 'project.json' or path.is_symlink():
        raise ValueError('expected a local project.json')
    folder = path.resolve().parent
    manifest = folder / 'project.sha256.json'
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict) or data.get('schema') != 2:
        raise ValueError('expected schema 2')
    for key in ('product', 'revision'):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError('missing ' + key)
    for key in ('targets', 'outputs'):
        values = data.get(key)
        if not isinstance(values, list) or not all(isinstance(v, str) and v.strip() for v in values):
            raise ValueError('expected a list of names in ' + key)
    if not data['targets']:
        raise ValueError('missing targets')
    names = ['project.json'] + data['outputs']
    for key in ('master', 'design_file'):
        if data.get(key) is not None:
            names.append(data[key])
    hashes = {}
    for name in names:
        if not isinstance(name, str) or not name.strip() or Path(name).is_absolute():
            raise ValueError('expected a relative file name')
        file = (folder / name).resolve()
        if folder not in file.parents or file == manifest or '..' in Path(name).parts:
            raise ValueError('invalid local path: ' + name)
        if not file.is_file() or file.stat().st_size == 0:
            raise ValueError('missing or empty file: ' + name)
        hashes[name] = digest(file)
    if record:
        with manifest.open('x', encoding='utf-8') as out:
            json.dump(hashes, out, ensure_ascii=False, indent=2, sort_keys=True)
    else:
        if manifest.is_symlink():
            raise ValueError('expected a local manifest')
        saved = json.loads(manifest.read_text(encoding='utf-8'))
        if not isinstance(saved, dict):
            raise ValueError('invalid hash manifest')
        changed = [k for k in hashes.keys() | saved.keys() if k not in hashes or hashes[k] != saved.get(k)]
        if changed:
            raise ValueError('changed: ' + ', '.join(sorted(changed)))
    print('recorded' if record else 'matched', len(hashes), 'files for', data['revision'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--record', action='store_true')
    args = parser.parse_args()
    try:
        check(args.project, args.record)
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(1, str(exc) + '\n')
