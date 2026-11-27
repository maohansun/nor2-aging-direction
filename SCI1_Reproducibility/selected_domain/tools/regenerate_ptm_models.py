#!/usr/bin/env python3
"""Reconstruct only SHA-verified locally owned derivative model files.

Python 3.6+; standard library only. Does not ship or download third-party PTM cards.
Requires readers to supply exactly matching permitted fresh-card files.
"""
import argparse,hashlib,json,pathlib,re,sys

def sha(b):return hashlib.sha256(b).hexdigest()
def fail(msg):raise ValueError(msg)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--spec',default=str(pathlib.Path(__file__).resolve().parent.parent/'model_reconstruction_spec.json'))
 p.add_argument('--ptm45',required=True,help='Reader supplied PTM45_fresh.lib with matching SHA256')
 p.add_argument('--ptm65',required=True,help='Reader supplied PTM65_fresh.lib with matching SHA256')
 p.add_argument('--output-dir',required=True)
 a=p.parse_args()
 spec=json.loads(pathlib.Path(a.spec).read_text(encoding='utf-8'))
 inp={'PTM45_fresh.lib':pathlib.Path(a.ptm45),'PTM65_fresh.lib':pathlib.Path(a.ptm65)}
 bases={}
 for name,src in inp.items():
  b=src.read_bytes();expected=spec['fresh_cards'][name]['sha256']
  if sha(b)!=expected:fail('FRESH_CARD_SHA_MISMATCH %s actual=%s expected=%s (stop; do not substitute other cards)'%(name,sha(b),expected))
  bases[name]=b
 results={}
 for item in spec['derived_cards']:
  lines=bases[item['base']].splitlines(True)
  for change in item['changes']:
   i=change['line_0idx']
   if not 0<=i<len(lines):fail('PATCH_LINE_OOB %s'%(item['file']))
   line=lines[i]
   if change['kind']=='vth0':
    m=re.match(rb'^(\s*\+vth0\s*=\s*)([-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][-+]?\d+)?)(.*)$',line,re.S)
    if m is None or m.group(2).decode('ascii')!=change['old']:
     fail('VTH0_PATCH_SOURCE_MISMATCH %s line=%d'%(item['file'],i))
    lines[i]=m.group(1)+change['new'].encode('ascii')+m.group(3)
   elif change['kind']=='model_rename':
    role=change['old'].encode('ascii')
    m=re.match(rb'^(\.model\s+)('+role+rb')(\s+'+role+rb'\s+level\s*=\s*54\s*\r?\n?)$',line,re.I)
    if m is None:fail('MODEL_NAME_PATCH_SOURCE_MISMATCH %s line=%d'%(item['file'],i))
    lines[i]=m.group(1)+change['new'].encode('ascii')+m.group(3)
   else:fail('UNEXPECTED_PATCH_TYPE '+change['kind'])
  result=b''.join(lines)
  if sha(result)!=item['sha256']:fail('REGENERATED_SHA_MISMATCH %s got=%s expected=%s'%(item['file'],sha(result),item['sha256']))
  results[item['file']]=result
 out=pathlib.Path(a.output_dir)
 if out.exists() and any(out.iterdir()):fail('OUTPUT_DIR_MUST_BE_EMPTY '+str(out))
 out.mkdir(parents=True,exist_ok=True)
 for name,b in bases.items():
  (out/name).write_bytes(b)
 for name,b in results.items():
  (out/name).write_bytes(b)
 receipt={'status':'PASS_24_MODELS_FROM_EXACT_FRESH_CARDS','fresh':{k:sha(v) for k,v in bases.items()},'derived':{k:sha(v) for k,v in sorted(results.items())},'third_party_model_cards_distributed':False}
 (out/'MODEL_REGEN_RECEIPT.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n',encoding='utf-8')
 print('MODEL_REGEN_GATE=PASS_24_SHA_VERIFIED')
 for k,v in sorted(receipt['fresh'].items()):print('FRESH %s %s'%(k,v))
 print('DERIVED=%d'%(len(results)))

if __name__=='__main__':
 try:main()
 except Exception as e:
  sys.stderr.write('MODEL_REGEN_GATE=FAIL_CLOSED: %s\n'%e)
  sys.exit(9)
