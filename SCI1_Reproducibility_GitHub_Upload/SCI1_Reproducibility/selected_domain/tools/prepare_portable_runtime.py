#!/usr/bin/env python3
"""Create local-path-rebound Step-2 reproduction workspace from source-verified netlists.

Changes ONLY .include/.lib path values in portable deck copies. Original decks
and frozen selection remain untouched. The locally rebound source is explicitly
NOT byte-identical to the original source; all hash bindings are documented.
Python 3.6+; standard library only. No simulator execution.
"""
import argparse,csv,hashlib,json,pathlib,re,sys,ast

def sha(b):return hashlib.sha256(b).hexdigest()
def shaf(p):return sha(p.read_bytes())
def fail(msg):raise ValueError(msg)

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--package-root',default=str(pathlib.Path(__file__).resolve().parent.parent))
 ap.add_argument('--models',required=True,help='Locally generated 24-card directory (not in public ZIP)')
 ap.add_argument('--out-dir',required=True,help='New empty directory, portable runtime; do not move it afterwards')
 a=ap.parse_args()
 root=pathlib.Path(a.package_root).resolve();models=pathlib.Path(a.models).resolve();out=pathlib.Path(a.out_dir).resolve()
 if out.exists() and any(out.iterdir()):fail('PORTABLE_DIR_NOT_EMPTY '+str(out))
 mapping=json.loads((root/'model_reference_mapping.json').read_text(encoding='utf-8'))
 for src,info in mapping.items():
  target=models/info['target_name']
  if not target.is_file() or shaf(target)!=info['target_sha256']:
   fail('MODEL_FILE_MISSING_OR_SHA_MISMATCH '+str(target))
 source_selection=(root/'selection_frozen_original.csv').read_bytes()
 if sha(source_selection)!='70f90cb054968e8694a8e982f2c539369abac45113ccfe1739b8b1d1611ba99d':
  fail('FROZEN_SELECTION_SHA_MISMATCH')
 import io
 reader=csv.DictReader(io.StringIO(source_selection.decode('utf-8')))
 rows=list(reader);fields=reader.fieldnames
 if len(rows)!=66:fail('SELECTION_SIZE_NE_66')
 copy_plan={}
 for row in rows:
  for state in ('fresh','n','p'):
   key=state+'_deck';fname=pathlib.Path(row[key]).name
   orig=root/'source_decks'/fname
   if not orig.is_file() or shaf(orig)!=row[state+'_sha256']:
    fail('SOURCE_DECK_SHA_MISMATCH '+fname)
   copy_plan[fname]=orig.read_bytes()
 if len(copy_plan)!=198:fail('SOURCE_DECK_COUNT_NE_198')
 pat=re.compile(rb'(?m)^(\s*\.(?:include|inc|lib)\s+["\'])([^"\'\r\n]+)(["\'])',re.I)
 translated={};audit=[]
 for name,data in sorted(copy_plan.items()):
  hits=[]
  def replace(m):
   old=m.group(2).decode('utf-8')
   if old not in mapping:fail('UNREGISTERED_INCLUDE '+name+' '+old)
   new=str(models/mapping[old]['target_name']).encode('utf-8')
   if b'"' in new or b"'" in new:fail('INVALID_MODEL_PATH '+str(new))
   hits.append((old,new.decode('utf-8')))
   return m.group(1)+new+m.group(3)
  after=pat.sub(replace,data)
  if not hits:fail('NO_INCLUDES '+name)
  recovered=after
  for old,new in hits:
   recovered=recovered.replace(new.encode('utf-8'),old.encode('utf-8'))
  if recovered!=data:fail('NON_INCLUDE_MUTATION '+name)
  translated[name]=after
  audit.append(dict(deck=name,source_sha256=sha(data),portable_sha256=sha(after),includes=len(hits),replacements='; '.join(x[1] for x in hits)))
 out.mkdir(parents=True,exist_ok=True)
 (out/'decks').mkdir(exist_ok=True)
 for fname,data in translated.items():(out/'decks'/fname).write_bytes(data)
 for r in rows:
  for s in ('fresh','n','p'):
   fname=pathlib.Path(r[s+'_deck']).name
   r[s+'_deck']=str(out/'decks'/fname)
   r[s+'_sha256']=sha(translated[fname])
 with (out/'selection_portable.csv').open('w',newline='',encoding='utf-8') as f:
  wr=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');wr.writeheader();wr.writerows(rows)
 new_sel_hash=shaf(out/'selection_portable.csv')
 original_tool=(root/'tools/nor2_r1_step2_ORIGINAL.py').read_bytes()
 want=b'SELECTION_SHA = "70f90cb054968e8694a8e982f2c539369abac45113ccfe1739b8b1d1611ba99d"'
 if original_tool.count(want)!=1:fail('ORIGINAL_TOOL_SELECTION_ANCHOR_MISSING_OR_DUP')
 patched=original_tool.replace(want,b'SELECTION_SHA = "'+new_sel_hash.encode('ascii')+b'"')
 ast.parse(patched.decode('utf-8'))
 (out/'nor2_r1_step2_PORTABLE.py').write_bytes(patched)
 with (out/'DECK_HASH_MAPPING.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(audit[0]),lineterminator='\n');w.writeheader();w.writerows(audit)
 receipt={'status':'PORTABLE_STATIC_STAGING_PASS_NO_SIMULATOR_EXECUTED','source_decks':198,'selection_points':66,'include_directives':sum(x['includes'] for x in audit),'models':len(mapping),'original_source_selection_sha256':sha(source_selection),'portable_selection_sha256':new_sel_hash,'source_step2_tool_sha256':sha(original_tool),'portable_step2_tool_sha256':sha(patched),'change_scope':'only 198 portable deck include paths; one Step2 source SELECTION_SHA literal and updated selection CSV','runtime_dir':str(out),'model_dir':str(models),'ngspice_executed':False}
 (out/'PORTABLE_STAGING_RECEIPT.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n',encoding='utf-8')
 print('PORTABLE_STAGE_GATE=PASS_198_DECKS_SHA_AND_INCLUDE_ONLY')
 print('MODEL_INCLUDE_REFERENCES=%d'%receipt['include_directives'])
 print('PORTABLE_SELECTION_SHA256=%s'%new_sel_hash)
 print('NO_SIMULATOR_EXECUTED=YES')

if __name__=='__main__':
 try:main()
 except Exception as exc:
  sys.stderr.write('PORTABLE_STAGE_GATE=FAIL_CLOSED: %s\n'%exc)
  sys.exit(10)
