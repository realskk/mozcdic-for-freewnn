# SPDX-License-Identifier: GPL-2.0-or-later
"""FreeWnn REV の編集用 EUC-JP テキストから一つずつ再生成する。"""
import argparse
import hashlib
from pathlib import Path
import subprocess


def build(source, target, atod, hinsi):
    if target.exists():
        raise FileExistsError(target)
    with source.open('rb') as stream:
        count = 0
        for row in stream:
            if row.strip() and not row.startswith(b'\\'):
                count += 1
        stream.seek(0)
        subprocess.run([atod, '-R', '-N', '-s', str(count + 1), '-h', hinsi, target],
                       stdin=stream, check=True)
    # atod が記録する生成ホスト・デバイス・inodeを配布用識別子に置換。
    data = target.read_bytes()
    if data[:16] != 'Ｗｎｎのファイル'.encode('euc_jp') or data[20:48] != data[48:76]:
        raise ValueError('Unexpected REV header')
    key = hashlib.sha256(data[76:]).digest()[:12] + b'mozcdic-release\0'
    with target.open('r+b') as stream:
        stream.seek(20)
        stream.write(key * 2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--atod', default='atod')
    parser.add_argument('--hinsi', required=True)
    args = parser.parse_args()
    build(args.source, args.output, args.atod, args.hinsi)
