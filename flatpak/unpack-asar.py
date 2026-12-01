#!/usr/bin/env python3
"""Unpack an Electron app.asar into a folder (Electron loads resources/app/ when there is no app.asar).

Used for the Flatpak repository: as hundreds of small files instead of one 430 MB archive, an update only
downloads the files that changed.   usage: unpack-asar.py resources/app.asar resources/app
"""
import json
import os
import shutil
import struct
import sys


def main(src, dst):
    with open(src, 'rb') as f:
        _, header_size = struct.unpack('<II', f.read(8))          # pickle: payload size, header size
        header_pickle = f.read(header_size)
        _, json_len = struct.unpack('<II', header_pickle[:8])     # pickle: payload size, string length
        header = json.loads(header_pickle[8:8 + json_len])
        base = 8 + header_size

        def walk(node, out):
            for name, entry in node['files'].items():
                path = os.path.join(out, name)
                if 'files' in entry:
                    os.makedirs(path, exist_ok=True)
                    walk(entry, path)
                elif 'link' in entry:
                    os.symlink(entry['link'], path)
                elif entry.get('unpacked'):
                    shutil.copy2(os.path.join(src + '.unpacked', os.path.relpath(path, dst)), path)
                else:
                    f.seek(base + int(entry['offset']))
                    left = int(entry['size'])
                    with open(path, 'wb') as o:
                        while left:
                            chunk = f.read(min(left, 1 << 20))
                            if not chunk:
                                raise SystemExit(f'truncated archive at {path}')
                            o.write(chunk)
                            left -= len(chunk)
                    os.chmod(path, 0o755 if entry.get('executable') else 0o644)

        os.makedirs(dst, exist_ok=True)
        walk(header, dst)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
