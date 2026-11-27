#!/usr/bin/env python3
"""Recreate the R2.3 135-row supplementary derivative from a frozen DataPort ZIP.

This script uses only the Python standard library, performs no SPICE simulation,
and never changes the source ZIP. All source/input hashes are checked before use.
"""

import argparse
import csv
import hashlib
import io
import json
import statistics
from decimal import Decimal, localcontext, ROUND_HALF_UP
from pathlib import Path
from zipfile import ZipFile

FROZEN_ZIP_SHA256 = 'c482e3e9c1ff11e2d2352ebcdb016f1bc52bd922dbb9f6b22374495c4b18aa2f'
SOURCES = {
    'S1_main_map_700_classifications.csv': '85b8becf97ac5eb46a2e213bb6d413971668704a3b1b13e7fc3ee47e2d13b7ff',
    'S1_plot_increment_pairs.csv': '18b41a1f228b99feff1c94e8daaa08a48e7abca98e6bda3bc99f76694aec05f7',
    'S1_main_map_fresh_delay_context_700.csv': '567da0c7c21ab13da199902c41e23f664bd65d7f917faff82c05c33dcd854910',
}
COLS = [
    'source_id','node','VDD_V','temp_C','N','edge','acquisition_domain','dwell_ns',
    'measurement_cycle','frozen_band_class','B_ps','delta_n_ps','delta_p_ps',
    'delta_n_minus_p_ps','Ddir_reported_ps','fresh_delay_ps',
    'delta_n_over_fresh_pct','delta_n_minus_p_over_delta_n_pct',
    'delta_n_minus_p_over_delta_p_pct','abs_Ddir_over_fresh_pct',
    'S1_plot_increment_pairs_data_row_1based',
    'increment_source_row_0based','source_row_index_0based',
    'S1_main_map_fresh_delay_context_data_row_1based',
    'source_table_row','source_measure_name','source_record_locator',
    'source_file','source_sha256','fresh_deck_sha256',
]


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with p.open('rb') as fh:
        for chunk in iter(lambda: fh.read(2 ** 20), b''):
            h.update(chunk)
    return h.hexdigest()


def records(raw):
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))


def key(r):
    return tuple(r[x] for x in ('node','VDD','temp_C','N','edge'))


def index_strict(rows, label):
    out = {}
    for i, row in enumerate(rows, 1):
        k = key(row)
        if k in out:
            raise ValueError('Duplicate 5-field key in %s: %r' % (label,k))
        out[k] = (i,row)
    return out


def pct(num,den):
    if den <= 0:
        raise ValueError('Nonpositive denominator')
    return num / den * Decimal(100)


def out_decimal(d):
    return str(d.quantize(Decimal('0.000000000001'), rounding=ROUND_HALF_UP))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-zip', required=True, type=Path, help='Unmodified DataPort 44-file submitted ZIP')
    ap.add_argument('--out-dir', default='.', type=Path)
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if sha_file(args.source_zip) != FROZEN_ZIP_SHA256:
        raise ValueError('STOP: FROZEN_SUBMISSION_ZIP_SHA256_MISMATCH')
    with ZipFile(args.source_zip) as z:
        if z.testzip() is not None:
            raise ValueError('ZIP_INTEGRITY_FAIL')
        if len(z.namelist()) != 44 or len(set(z.namelist())) != 44:
            raise ValueError('ZIP_MEMBER_COUNT_OR_DUPLICATES')
        source_rows = {}
        for name,want in SOURCES.items():
            raw = z.read(name)
            if sha_bytes(raw) != want:
                raise ValueError('SOURCE_CSV_SHA256_MISMATCH: ' + name)
            source_rows[name] = records(raw)

    band = source_rows['S1_main_map_700_classifications.csv']
    pairs = source_rows['S1_plot_increment_pairs.csv']
    fresh = source_rows['S1_main_map_fresh_delay_context_700.csv']
    if tuple(map(len, (band,pairs,fresh))) != (700,700,700):
        raise ValueError('SOURCE_ROW_COUNT_UNEXPECTED')
    band_index = index_strict(band,'frozen classes')
    fresh_index = index_strict(fresh,'fresh delay')
    if set(band_index) != set(fresh_index) or set(band_index) != set(key(x) for x in pairs):
        raise ValueError('SOURCE_KEYS_NOT_ONE_TO_ONE')

    all_output = []
    high_precision_stats = {k: [] for k in ('n_fresh','n_ratio','p_ratio','abs_fresh')}
    with localcontext() as ctx:
        ctx.prec = 60
        for row_num,r in enumerate(pairs,1):
            k = key(r)
            frozen = band_index[k][1]
            fresh_row_num, fr = fresh_index[k]
            for field in ('Ddir_ps','B_ps','frozen_band_class'):
                if r[field] != frozen[field]:
                    raise ValueError('FROZEN_CLASSIFICATION_MISMATCH: '+str(k)+' '+field)
            if fr['frozen_band_class'] != frozen['frozen_band_class']:
                raise ValueError('FRESH_CLASSIFICATION_MISMATCH: '+str(k))
            if r['Ddir_ps'] != fr['Ddir_reported_ps']:
                raise ValueError('FRESH_DDIR_MISMATCH: '+str(k))
            if r['edge'] != 'TPHL' or r['frozen_band_class'] != 'n':
                continue
            n, p, ddir, f, b = [Decimal(x) for x in (
                r['delta_n_ps'],r['delta_p_ps'],r['Ddir_ps'],fr['fresh_delay_ps'],r['B_ps'])]
            if not (n > p > 0 and f > 0 and b > 0 and ddir < -b):
                raise ValueError('DIRECTION_OR_DENOMINATOR_BAD: '+str(k))
            if (n - p) != -ddir:
                raise ValueError('DDIR_NOT_EQUAL_SIGNED_INCREMENT_DIFFERENCE: '+str(k))
            if r['class'] != 'nMOS' or r['file_direction'] != 'n':
                raise ValueError('CLASS_LINKAGE_ERROR: '+str(k))
            values = {
                'n_fresh':pct(n,f),
                'n_ratio':pct(n-p,n),
                'p_ratio':pct(n-p,p),
                'abs_fresh':pct(abs(ddir),f),
            }
            for field,value in values.items():
                high_precision_stats[field].append(value)
            out = {
                'source_id':fr['source_id'], 'node':r['node'], 'VDD_V':r['VDD'],
                'temp_C':r['temp_C'], 'N':r['N'], 'edge':r['edge'],
                'acquisition_domain':fr['acquisition_domain'],
                'dwell_ns':fr['dwell_ns'],'measurement_cycle':fr['measurement_cycle'],
                'frozen_band_class':r['frozen_band_class'], 'B_ps':r['B_ps'],
                'delta_n_ps':r['delta_n_ps'],'delta_p_ps':r['delta_p_ps'],
                'delta_n_minus_p_ps':str(n-p),'Ddir_reported_ps':r['Ddir_ps'],
                'fresh_delay_ps':fr['fresh_delay_ps'],
                'delta_n_over_fresh_pct':out_decimal(values['n_fresh']),
                'delta_n_minus_p_over_delta_n_pct':out_decimal(values['n_ratio']),
                'delta_n_minus_p_over_delta_p_pct':out_decimal(values['p_ratio']),
                'abs_Ddir_over_fresh_pct':out_decimal(values['abs_fresh']),
                'S1_plot_increment_pairs_data_row_1based':str(row_num),
                'increment_source_row_0based':r['increment_source_row'],
                'source_row_index_0based':r['source_row_index'],
                'S1_main_map_fresh_delay_context_data_row_1based':str(fresh_row_num),
                'source_table_row':fr['source_table_row'],
                'source_measure_name':fr['source_measure_name'],
                'source_record_locator':fr['source_record_locator'],
                'source_file':fr['source_file'],'source_sha256':fr['source_sha256'],
                'fresh_deck_sha256':fr['fresh_deck_sha256'],
            }
            all_output.append(out)
    if len(all_output)!=135:
        raise ValueError('EXPECTED_EXACTLY_135_RESOLVED_NMOS_TPHL_ROWS')
    if len(set(x['source_id'] for x in all_output))!=135:
        raise ValueError('SOURCE_ID_NOT_UNIQUE')
    want_rounds = {
       'n_fresh':('1.34','1.78','2.72'),
       'n_ratio':('0.11','13.09','48.01'),
       'p_ratio':('0.11','15.06','92.34'),
       'abs_fresh':('0.00','0.21','0.79'),
    }
    stats = {}
    for label,data in high_precision_stats.items():
        values = sorted(data)
        stats[label] = {
            'minimum_pct':str(values[0]),'median_pct':str(values[67]),
            'maximum_pct':str(values[-1]),
        }
        target = want_rounds[label]
        actual = tuple(str(x.quantize(Decimal('0.01'),rounding=ROUND_HALF_UP)) for x in (values[0],values[67],values[-1]))
        if actual!=target:
            raise ValueError('SUMMARY_EXPECTATION_MISMATCH %s: %s != %s'%(label,actual,target))

    output = args.out_dir / 'derived_R2_3_increment_ratios_135.csv'
    with output.open('w',encoding='utf-8',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=COLS, lineterminator='\n')
        w.writeheader()
        w.writerows(all_output)
    # Independent readback from output; every output row still identifies original inputs.
    with output.open(encoding='utf-8',newline='') as fh:
        reload=list(csv.DictReader(fh))
    if reload != all_output or len(reload)!=135:
        raise ValueError('OUTPUT_CSV_READBACK_FAILED')
    receipt = {
        'status':'PASS_DERIVED_SOURCE_ONLY_NONCERTIFYING',
        'generator_script_sha256':sha_file(Path(__file__).resolve()),
        'derived_csv':output.name,'derived_csv_sha256':sha_file(output),
        'derived_csv_bytes':output.stat().st_size,'derived_csv_data_rows':len(all_output),
        'derived_csv_columns':len(COLS),
        'dataset_source_archive_sha256':FROZEN_ZIP_SHA256,
        'dataset_source_archive_member_count':44,
        'source_csv_sha256':SOURCES,
        'frozen_selection':'edge==TPHL AND frozen_band_class==n',
        'source_linkage_key':['node','VDD','temp_C','N','edge'],
        'source_ids_unique':len(set(x['source_id'] for x in all_output)),
        'source_row_membership_and_ddir_identity':'PASS_135_OF_135',
        'summary_unrounded_percent':stats,
        'rounded_percent_fields':12,
        'new_spice_simulations':False,
        'original_archive_modified':False,
        'data_port_version_changed':False,
        's0_s13_v4_modified':False,
        'scope':'Supplementary derivative for Reviewer 2 Concern 3; not part of the deposited 44-file DataPort archive; final publication placement pending',
    }
    rp = args.out_dir / 'R2_3_derived_audit_receipt.json'
    rp.write_text(json.dumps(receipt, indent=2, ensure_ascii=False,sort_keys=True)+'\n',encoding='utf-8')
    print('R2_3_DERIVED=PASS_SOURCE_ONLY_NONCERTIFYING')
    print('SOURCE_ZIP_SHA256='+FROZEN_ZIP_SHA256)
    print('DERIVED_ROWS=135;COLS='+str(len(COLS)))
    print('DERIVED_CSV='+str(output))
    print('DERIVED_CSV_SHA256='+sha_file(output))
    print('RECEIPT='+str(rp))
    for label,s in stats.items():
        print(label.upper()+'_MIN_MEDIAN_MAX='+','.join(s[k] for k in ('minimum_pct','median_pct','maximum_pct')))


if __name__=='__main__':
    main()
