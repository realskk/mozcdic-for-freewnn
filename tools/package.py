# SPDX-License-Identifier: GPL-2.0-or-later
"""照合済みの辞書を出典別にまとめる。入力先のほかのファイルは収録しない。"""
import hashlib
import json
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized(info):
    if not info.isfile():
        raise ValueError(info.name)
    info.uid = info.gid = 0
    info.uname = info.gname = ''
    info.mode = 0o644
    info.mtime = 0
    return info


def package(work, destination):
    destination.mkdir()
    records = json.loads((ROOT / 'catalog.json').read_text())
    checks = []
    for key, record in records.items():
        title = 'mozcdic-' + key + '-20261219'
        target = destination / (title + '.tar.gz')
        with tarfile.open(target, 'w:gz', compresslevel=6) as archive:
            files = {}
            for name, item in record['dictionaries'].items():
                for directory, suffix in [('src', '.euc'), ('out', '.dic')]:
                    source = work / directory / (name + suffix)
                    if digest(source) != item[suffix]:
                        raise ValueError(str(source))
                    files[directory + '/' + name + suffix] = source
            for path in sorted((ROOT / 'licenses' / key).iterdir()):
                files['licenses/' + path.name] = path
            for name in ('README.md', 'INSTALL.md', 'SOURCES.md', 'COPYING',
                         'catalog.json', 'tools/build.py', 'examples/add-dictionaries.el'):
                files[name] = ROOT / name
            for name, path in files.items():
                archive.add(path, title + '/' + name, recursive=False, filter=normalized)
        checks.append(digest(target) + '  ' + target.name)
    (destination / 'SHA256SUMS').write_text('\n'.join(checks) + '\n')


if __name__ == '__main__':
    package(Path(sys.argv[1]), Path(sys.argv[2]))
