#!/usr/bin/env python3
"""Copy skills into an existing project. No network, no overwrites."""
import argparse
from pathlib import Path
import hashlib
import shutil
import sys
import os

def ignored(name):
    return name == '__pycache__' or name.endswith(('.pyc', '.pyo'))

def snapshot(path):
    if not path.is_dir() or path.is_symlink():
        return None
    out = {}
    for root, dirs, files in os.walk(path, followlinks=False):
        base = Path(root)
        if any((base / n).is_symlink() for n in dirs + files):
            return None
        dirs[:] = sorted(n for n in dirs if not ignored(n))
        for n in sorted(files):
            if ignored(n): continue
            f = base / n
            if not f.is_file(): return None
            out[f.relative_to(path).as_posix()] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out

def main():
    source = Path(__file__).resolve().parent / 'skills'
    names = sorted(p.name for p in source.iterdir() if (p / 'SKILL.md').is_file())
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', type=Path, required=True)
    p.add_argument('--agent', choices=['shared','claude','all'], default='shared')
    p.add_argument('--only', nargs='+', choices=names)
    p.add_argument('--dry-run', action='store_true')
    a = p.parse_args()
    project = a.project.resolve()
    if not project.is_dir():
        p.error('Project must be an existing directory')
    roots = {'shared':['.agents'], 'claude':['.claude'], 'all':['.agents','.claude']}[a.agent]
    plan, conflicts = [], []
    for base in roots:
        parent = project / base / 'skills'
        if any(x.is_symlink() or (x.exists() and not x.is_dir()) for x in (parent.parent,parent)):
            conflicts.append(str(parent)); continue
        for name in dict.fromkeys(a.only or names):
            src, dst = source / name, parent / name
            if snapshot(src) is None:
                conflicts.append(str(src)); continue
            if dst.exists() or dst.is_symlink():
                if snapshot(dst) is not None and snapshot(dst) == snapshot(src):
                    print('UNCHANGED', dst)
                else:
                    conflicts.append(str(dst))
            else:
                plan.append((src,dst))
    if conflicts:
        for c in conflicts: print('CONFLICT', c, file=sys.stderr)
        print('No changes made. Compare and back up existing folders manually.', file=sys.stderr)
        return 2
    for src,dst in plan:
        print('WOULD INSTALL' if a.dry_run else 'INSTALL', dst)
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src,dst,ignore=lambda _path,names: [n for n in names if ignored(n)])
    return 0

if __name__ == '__main__':
    sys.exit(main())
