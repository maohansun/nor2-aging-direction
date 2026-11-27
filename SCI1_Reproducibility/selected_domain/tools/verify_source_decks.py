#!/usr/bin/env python3
"""No-simulator source integrity check for a 66-point / 198-deck candidate release."""
import pathlib,csv,json,hashlib,sys,re

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def run():
 root=pathlib.Path(__file__).resolve().parent.parent
 frozen=root/'selection_frozen_original.csv'
 if sha(frozen)!='70f90cb054968e8694a8e982f2c539369abac45113ccfe1739b8b1d1611ba99d':raise ValueError('SELECTION_SHA256_FAIL')
 with frozen.open(newline='',encoding='utf-8') as f:rows=list(csv.DictReader(f))
 if len(rows)!=66:raise ValueError('SELECTION_ROWS_NE_66')
 mapping=json.loads((root/'model_reference_mapping.json').read_text(encoding='utf-8'))
 if len(mapping)!=24:raise ValueError('MODEL_MAPPING_NE_24')
 seen={};ninc=0
 for r in rows:
  for kind in ('fresh','n','p'):
   fname=pathlib.Path(r[kind+'_deck']).name
   source=root/'source_decks'/fname
   if sha(source)!=r[kind+'_sha256']:raise ValueError('DECK_SHA256_FAIL '+fname)
   seen[fname]=r[kind+'_sha256']
   lines=source.read_text(encoding='utf-8').splitlines()
   inc=[re.search(r'^\s*\.(?:include|inc|lib)\s+["\']([^"\']+)',line,re.I).group(1) for line in lines if re.search(r'^\s*\.(?:include|inc|lib)\s+["\']([^"\']+)',line,re.I)]
   if not inc:raise ValueError('DECK_NO_INCLUDE '+fname)
   for ref in inc:
    if ref not in mapping:raise ValueError('UNKNOWN_MODEL_REF '+fname+' '+ref)
   ninc+=len(inc)
 if len(seen)!=198 or ninc!=216:raise ValueError('COVERAGE_COUNTS_FAIL')
 for p in root.rglob('*'):
  if p.is_file() and p.suffix.lower() in ('.lib','.raw','.diff'):
   raise ValueError('PROHIBITED_RESTRICTED_FILE_IN_RELEASE '+str(p))
 print('PUBLIC_SOURCE_GATE=PASS_198_ORIGINAL_DECKS')
 print('FROZEN_SELECTION_POINTS=66; MODEL_REFERENCES=216; MODEL_DEPENDENCIES=24')
 print('PRIVATE_MODEL_CARDS_IN_RELEASE=0; SPICE_EXECUTED=NO')

if __name__=='__main__':
 try:run()
 except Exception as e:
  sys.stderr.write('PUBLIC_SOURCE_GATE=FAIL_CLOSED: %s\n'%e)
  sys.exit(7)
