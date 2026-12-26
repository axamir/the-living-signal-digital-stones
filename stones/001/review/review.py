#!/usr/bin/env python3
"""Offline package and replay review for Digital Stone 001 RC1.
Does not contact OpenAI, calendars, or Bitcoin nodes; no writes to the target.
For a Bitcoin anchoring verdict use official OpenTimestamps verification separately.
"""
import argparse, hashlib, io, json, os, platform, re, shutil, subprocess, sys, tempfile, zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from xml.sax.saxutils import escape

ZIP_HASH='947673d2436d46c2ac9ca921a38515a0f03574b15de663a15fc84f1155a4c36b'
ZIP_SIZE=707867
SVG_HASH='4e11956ac90d4362746731757afe2ff9639102b477a2d260c9af26af82a7a47a'
PNG_HASH='edef30776fa2e37aec4063aa5940fffc04d7f6b6fdecf5e6d5684c01a860bddc'
EXPECTED={'Recovered-Design-Source.svg':(2349,SVG_HASH),'Winter-Pause.png':(268069,PNG_HASH),'Design-Re-render-2026-12-26.png':(268069,PNG_HASH)}
def sha(b):return hashlib.sha256(b).hexdigest()
def safe_name(s):
 p=PurePosixPath(s);return bool(s and not p.is_absolute() and '..' not in p.parts and '\\' not in s)

def pixel_check(original, replay):
 try:from PIL import Image
 except ImportError:return {'status':'not_tested','reason':'Pillow unavailable'}
 with Image.open(io.BytesIO(original)) as orig, Image.open(io.BytesIO(replay)) as rep:
  x=orig.convert('RGBA');y=rep.convert('RGBA');xd=list(x.size);yd=list(y.size)
  if x.size!=y.size:return {'status':'different_dimensions','original_dimensions':xd,'replay_dimensions':yd}
  xx=x.tobytes();yy=y.tobytes();n=len(xx)//4; equal=sum(xx[i:i+4]==yy[i:i+4] for i in range(0,len(xx),4))
  return {'status':'exact_rgba_match' if equal==n else 'rgba_mismatch','dimensions':xd,'exact_rgba_pixels':equal,'total_pixels':n,'pillow_version':Image.__version__}

def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('archive',type=Path);g=a.add_mutually_exclusive_group();g.add_argument('--rerender',action='store_true',help='invoke local Inkscape with packaged fonts isolated using fontconfig');g.add_argument('--replay-png',type=Path,help='compare a separately rendered PNG');a.add_argument('--receipt',type=Path,help='inspect detached .ots offline with locally installed official ots CLI; does not validate blockchain');a.add_argument('--negative-control',action='store_true',help='append one byte IN MEMORY and ensure target fingerprint changes');x=a.parse_args()
 r={'case':'LS-OBS-2026-12-25-01','tested_release':'Digital Stone 001 RC1','run_utc':datetime.now(timezone.utc).isoformat(),'environment':{'os':platform.platform(),'python':platform.python_version()},'A_package':{},'B_replay':{'status':'not_tested','reason':'choose --rerender or --replay-png'},'C_history':{'status':'not_assessed_by_script','reason':'requires separately considered historical evidence; technical replay is not event verification'}}
 try:
  if x.archive.stat().st_size!=ZIP_SIZE: # calculate digest for transparency; no archive extraction
   data=x.archive.read_bytes() if x.archive.stat().st_size<5_000_000 else None
   r['A_package']={'status':'target_mismatch','size_bytes':x.archive.stat().st_size,'sha256':sha(data) if data is not None else None,'reason':'not the exact frozen target; archive not extracted'};print(json.dumps(r,indent=2));return 1
  data=x.archive.read_bytes();digest=sha(data)
  r['A_package']={'size_bytes':len(data),'sha256':digest,'status':'exact_target' if digest==ZIP_HASH else 'target_mismatch'}
  if digest!=ZIP_HASH:print(json.dumps(r,indent=2));return 1
  if x.negative_control:r['A_package']['negative_control']={'method':'one extra byte appended to an in-memory copy','modified_size_bytes':len(data)+1,'modified_sha256':sha(data+b'\x00'),'mismatch_detected':sha(data+b'\x00')!=ZIP_HASH}
  with zipfile.ZipFile(io.BytesIO(data)) as z:
   names=z.namelist();assert len(names)==len(set(names)) and all(safe_name(s) for s in names), 'unsafe or duplicate entries';assert z.testzip() is None
   raw={n:z.read(n) for n in names};manifest={}
   for l in raw['SHA256SUMS.txt'].decode('utf-8').splitlines():
    h,n=l.split('  ',1);assert safe_name(n) and n not in manifest and re.fullmatch('[0-9a-f]{64}',h), 'invalid manifest';manifest[n]=h
   assert set(manifest)==set(raw)-{'SHA256SUMS.txt'}, 'manifest coverage mismatch';assert all(sha(raw[n])==h for n,h in manifest.items()), 'payload hash mismatch'
   for n,(sz,h) in EXPECTED.items():assert len(raw[n])==sz and sha(raw[n])==h, 'unexpected artifact '+n
   r['A_package'].update({'entries':len(raw),'manifest_entries_verified':len(manifest),'archived_original_and_replay_byte_equal':raw['Winter-Pause.png']==raw['Design-Re-render-2026-12-26.png'],'receipt':{'status':'not_tested'}})
   if x.receipt:
    rec={'file_sha256':sha(x.receipt.read_bytes()),'file_bytes':x.receipt.stat().st_size}
    if not shutil.which('ots'):rec.update(status='not_tested',reason='official ots CLI not on PATH')
    else:
     cp=subprocess.run(['ots','--no-cache','info',str(x.receipt)],capture_output=True,text=True);rec.update(raw_output=cp.stdout+cp.stderr,exit_code=cp.returncode)
     m=re.search(r'File sha256 hash:\s*([a-f0-9]{64})',cp.stdout,re.I)
     rec['target_sha256']=m.group(1).lower() if m else None
     if cp.returncode or not m:rec['status']='could_not_decode'
     elif rec['target_sha256']!=ZIP_HASH:rec['status']='wrong_target'
     elif ('BitcoinBlockHeaderAttestation' in cp.stdout or 'Bitcoin block' in cp.stdout):rec['status']='contains_block_reference_not_independently_verified'
     elif 'PendingAttestation' in cp.stdout:rec['status']='pending_calendar_receipts'
     else:rec['status']='decoded_no_recognized_attestation'
    r['A_package']['receipt']=rec
   replay=None
   if x.replay_png:
    replay=x.replay_png.read_bytes();r['B_replay']={'source':'reviewer_supplied_png','environment':'reviewer must report renderer/font details; provenance not established by this script'}
   elif x.rerender:
    renderer=shutil.which('inkscape')
    if not renderer:r['B_replay']={'status':'not_tested','reason':'Inkscape unavailable'}
    else:
     with tempfile.TemporaryDirectory(prefix='stone001-review-') as d:
      t=Path(d);(t/'fonts').mkdir();(t/'cache').mkdir();(t/'profile').mkdir()
      for n in [k for k in raw if k.startswith('fonts/') and k.endswith('.ttf')]: (t/n).write_bytes(raw[n])
      (t/'design.svg').write_bytes(raw['Recovered-Design-Source.svg'])
      fc=t/'fonts.conf';fc.write_text(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd"><fontconfig><dir>{escape(str(t/"fonts"))}</dir><cachedir>{escape(str(t/"cache"))}</cachedir></fontconfig>',encoding='utf-8')
      env=dict(os.environ,FONTCONFIG_FILE=str(fc),XDG_CACHE_HOME=str(t/'cache'),INKSCAPE_PROFILE_DIR=str(t/'profile'))
      ver=subprocess.run([renderer,'--version'],env=env,capture_output=True,text=True)
      cmd=[renderer,str(t/'design.svg'),'--export-type=png',f'--export-filename={t/"replay.png"}'];cp=subprocess.run(cmd,env=env,capture_output=True,text=True)
      r['B_replay']={'source':'fresh_local_render','renderer':ver.stdout.strip(),'font_strategy':'bundled Noto Naskh Arabic 2.004 fonts, temporary Fontconfig (OS may ignore)','font_hashes':{n:manifest[n] for n in manifest if n.endswith('.ttf')},'command':'inkscape design.svg --export-type=png --export-filename=replay.png','exit_code':cp.returncode,'warnings':cp.stderr}
      if cp.returncode==0 and (t/'replay.png').is_file():replay=(t/'replay.png').read_bytes()
      else:r['B_replay'].update(status='not_tested',reason='renderer did not produce an output')
   if replay is not None:
    original=raw['Winter-Pause.png'];pixels=pixel_check(original,replay);equal=original==replay
    r['B_replay'].update(status='exact_png_byte_match' if equal else 'png_bytes_differ',replay_bytes=len(replay),replay_sha256=sha(replay),byte_identical=equal,decoded_rgba=pixels)
  print(json.dumps(r,indent=2,ensure_ascii=False));return 0
 except (AssertionError, OSError, ValueError, KeyError, zipfile.BadZipFile) as e:
  r['error']=str(e);print(json.dumps(r,indent=2,ensure_ascii=False));return 2
if __name__=='__main__':sys.exit(main())
