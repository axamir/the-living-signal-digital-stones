#!/usr/bin/env python3
"""Offline integrity checks; optional independent Inkscape re-render. No network or writes to evidence."""
import argparse, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parent
SVG='Recovered-Design-Source.svg'; PNG='Winter-Pause.png'; RENDER='Design-Re-render-2026-12-26.png'
EXPECTED={SVG:(2349,'4e11956ac90d4362746731757afe2ff9639102b477a2d260c9af26af82a7a47a'),PNG:(268069,'edef30776fa2e37aec4063aa5940fffc04d7f6b6fdecf5e6d5684c01a860bddc'),RENDER:(268069,'edef30776fa2e37aec4063aa5940fffc04d7f6b6fdecf5e6d5684c01a860bddc')}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def require(test,label):
    if not test: print('FAIL:',label); raise SystemExit(1)
    print('PASS:',label)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rerender',action='store_true',help='requires local Inkscape 1.4 and fontconfig');a=p.parse_args()
    names=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest,name=line.split('  ',1); f=(ROOT/name).resolve();require(ROOT in f.parents and f.is_file() and name not in names, 'valid manifest entry '+name);names.add(name);require(sha(f)==digest,'SHA-256 '+name)
    require(names=={x.relative_to(ROOT).as_posix() for x in ROOT.rglob('*') if x.is_file()}-{'SHA256SUMS.txt'},'manifest covers all package files')
    for name,(size,digest) in EXPECTED.items():
        f=ROOT/name;require(f.stat().st_size==size and sha(f)==digest,'expected artifact '+name)
    require((ROOT/PNG).read_bytes()==(ROOT/RENDER).read_bytes(),'archived original and replay identical')
    if a.rerender:
        with tempfile.TemporaryDirectory(prefix='stone-replay-') as t:
            tmp=Path(t);(tmp/'cache').mkdir();(tmp/'profile').mkdir(); fc=tmp/'fonts.conf'; font_dir=escape(str(ROOT/'fonts')); cache=escape(str(tmp/'cache'))
            fc.write_text(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><dir>{font_dir}</dir><cachedir>{cache}</cachedir></fontconfig>',encoding='utf-8')
            env=dict(os.environ,FONTCONFIG_FILE=str(fc),XDG_CACHE_HOME=str(tmp/'cache'),INKSCAPE_PROFILE_DIR=str(tmp/'profile'))
            v=subprocess.check_output(['inkscape','--version'],env=env,text=True).strip();print('Renderer:',v)
            f=tmp/'re-render.png';subprocess.run(['inkscape',str(ROOT/SVG),'--export-type=png',f'--export-filename={f}'],env=env,check=True)
            print('Re-render SHA-256:',sha(f));require(f.read_bytes()==(ROOT/PNG).read_bytes(),'new isolated, bundled-font render byte-identical')
    print('Limits: checks validate bytes and replay, not event time, authorship, or causal provenance.')
if __name__=='__main__':main()
