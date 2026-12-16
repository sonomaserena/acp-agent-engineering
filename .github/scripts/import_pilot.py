"""Validate and extract the one approved public ext-tasks knowledge pilot."""
import argparse
import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path

ARCHIVE_SHA = '03778915efed4e63763daa875e27af6ecde403a7863600e66f08a863297b8c80'
MANIFEST_SHA = 'fb368bcbfb6921269fbbe0af5c318d63aad379136e267acdbc4cc30562548343'
PIN = '09781e83a0ff0367b7df591ceb21ad9562d0e229'
MANIFEST = '.repository-compiler.json'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_json(data):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Duplicate JSON key')
            result[key] = value
        return result
    return json.loads(data, object_pairs_hook=pairs)


def safe_name(name):
    parts = name.split('/')
    if (any(not re.fullmatch(r'[A-Za-z0-9_.-]+', p) or p in ('.', '..')
            or p.lower() in ('.git', '.github', '.gitattributes', '.gitmodules')
            or p.endswith('.') for p in parts)
            or len(parts) > 2 or (len(parts) == 2 and parts[0] != 'categories')
            or not name.endswith(('.md', '.json', '.yaml'))):
        raise ValueError('Unsafe library path: ' + repr(name))
    return name


def validate(archive, expected_archive=ARCHIVE_SHA):
    if archive.is_symlink() or not archive.is_file() or archive.stat().st_size > 1024**2:
        raise ValueError('Invalid or oversized archive')
    if digest(archive.read_bytes()) != expected_archive:
        raise ValueError('Archive SHA-256 mismatch')
    files, folded = {}, set()
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        if len(entries) != 31 or sum(i.file_size for i in entries) > 1024**2:
            raise ValueError('Unexpected member count or expanded size')
        for info in entries:
            name = info.orig_filename
            mode = stat.S_IFMT(info.external_attr >> 16)
            if (not name.startswith('knowledge/') or info.is_dir()
                    or mode not in (0, stat.S_IFREG) or info.flag_bits & 1):
                raise ValueError('Unexpected or nonregular member')
            rel = safe_name(name[len('knowledge/'):])
            if rel.casefold() in folded:
                raise ValueError('Duplicate or case-colliding path')
            folded.add(rel.casefold())
            data = z.read(info)
            if len(data) != info.file_size:
                raise ValueError('Member size mismatch')
            data.decode('utf-8', errors='strict')
            files[rel] = data
    raw = files.get(MANIFEST, b'')
    if digest(raw) != MANIFEST_SHA:
        raise ValueError('Manifest SHA-256 mismatch')
    manifest = unique_json(raw)
    if (manifest['generator'] != 'repository-compiler' or manifest['source'] != PIN
            or manifest['cache_version'] != 2 or len(manifest['files']) != 30
            or set(files) != set(manifest['files']) | {MANIFEST}):
        raise ValueError('Manifest inventory or revision mismatch')
    for name, expected in manifest['files'].items():
        if digest(files[safe_name(name)]) != expected:
            raise ValueError('Output SHA-256 mismatch: ' + name)
    return files


def extract(archive, output):
    files = validate(archive)
    output.mkdir(parents=False, exist_ok=False)
    for name, data in sorted(files.items()):
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as f:
            f.write(data)
    return {'files': len(files), 'bytes': sum(map(len, files.values())),
            'source': PIN, 'archive_sha256': ARCHIVE_SHA, 'manifest_sha256': MANIFEST_SHA}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    print(json.dumps(extract(args.archive, args.output), indent=2))
