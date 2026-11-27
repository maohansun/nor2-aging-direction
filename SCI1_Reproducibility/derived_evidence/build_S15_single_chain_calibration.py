#!/usr/bin/env python3
"""Build S15_single_chain_calibration.csv (Supplementary Table S15) without simulation.

Inputs (SHA-256 pinned below):
  M2_STAGE_DJ.csv                archived per-chain, per-stage d_j records (6,300 rows)
  M2_STAGE_DJ_DECIMAL_AUDIT.csv  decimal audit of the same records
  S5 observations                S5_campaign_endpoint_Ddir_700.csv, given either directly or as the
                                 deposited DataPort archive ZIP that contains it
Python 3.6+ standard library only.
Usage: python3 build_S15_single_chain_calibration.py M2_STAGE_DJ.csv M2_STAGE_DJ_DECIMAL_AUDIT.csv \
           (S5_campaign_endpoint_Ddir_700.csv | DataPort.zip) [OUTPUT.csv]
"""
import csv
import hashlib
import io
import math
import statistics
import sys
import zipfile
from collections import defaultdict
from decimal import Decimal

PIN = {
    "stage": "398a414588c35c30119b474be31be4b6e377f0d602a680d90d132eadb80d0502",
    "audit": "e24613c7a3ab1c3ff0dc3bc9c18efdd39a0a4395bb9162c842a98ba5fa2784a8",
    "archive_zip": "c482e3e9c1ff11e2d2352ebcdb016f1bc52bd922dbb9f6b22374495c4b18aa2f",
    "s5_csv": "8a04b35c65654478ac9b3a4b022cc676bdfa59fff02c97e3b9ec67c02306accf",
}

GROUP_FIELDS = ('family', 'node', 'VDD', 'temp_C', 'config', 'edge')
PATH_FIELDS = GROUP_FIELDS + ('N',)
LENGTHS = (3, 5, 7, 9, 11, 13, 15)


def read_csv(path):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def zip_csv(z, name):
    with z.open(name) as f:
        return list(csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')))


def group_key(record):
    return tuple(record[f] for f in GROUP_FIELDS)


def path_key(record):
    return group_key(record) + (int(record['N']),)


def s12_key(record):
    return ('ND' if record['topology'] == 'NAND2' else 'FS',) + tuple(record[f] for f in GROUP_FIELDS[1:])


def read_and_check_stage(stage_file, audit_file):
    rows = read_csv(stage_file)
    audit = read_csv(audit_file)
    if len(rows) != 6300 or len(audit) != 6300:
        raise ValueError('Expected 6300 stage rows in each file')
    indexed = defaultdict(list)
    for i, (r, a) in enumerate(zip(rows, audit), 1):
        for key in rows[0]:
            if r[key] != a.get(key):
                raise ValueError('Stage/decimal-audit row mismatch at %d / %s' % (i, key))
        # Higher-precision decimal audit value is not the *literal exact binary64*
        # value of the printed dj_ps string. Both must round to the same float64.
        if float(a['dj_ps_decimal']) != float(r['dj_ps']):
            raise ValueError('Numeric stage/decimal discrepancy at row %d' % i)
        indexed[path_key(r)].append(r)
    if len(indexed) != 700:
        raise ValueError('Expected 700 unique paths, got %d' % len(indexed))
    for key, group in indexed.items():
        n = key[-1]
        if len(group) != n or set(int(r['j']) for r in group) != set(range(1, n + 1)):
            raise ValueError('Missing/duplicated stage index %r' % (key,))
        for r in group:
            # Structural class is local output edge, not a physical-aging label.
            j = int(r['j'])
            expected = ('negative' if j % 2 else 'positive') if key[-2] == 'tPHL' else ('positive' if j % 2 else 'negative')
            if r['structural_class'] != expected:
                raise ValueError('Unexpected structural class at %r j=%d' % (key, j))
        group.sort(key=lambda r: int(r['j']))
    groups = set(k[:-1] for k in indexed)
    family_counts = {'FS': sum(1 for k in groups if k[0] == 'FS'),
                     'ND': sum(1 for k in groups if k[0] == 'ND')}
    if len(groups) != 100 or family_counts != {'FS': 80, 'ND': 20}:
        raise ValueError('Unexpected group composition %r' % family_counts)
    for k in groups:
        if set(n for p in indexed if p[:-1] == k for n in [p[-1]]) != set(LENGTHS):
            raise ValueError('Incomplete odd-length series %r' % (k,))
    return indexed, family_counts


def calibrate(indexed, group, calibration_lengths):
    arrays = [indexed[group + (n,)] for n in calibration_lengths]
    interior_plus = [float(r['dj_ps']) for array in arrays for r in array[1:-1] if r['structural_class'] == 'positive']
    interior_minus = [-float(r['dj_ps']) for array in arrays for r in array[1:-1] if r['structural_class'] == 'negative']
    if not interior_plus or not interior_minus:
        return None
    return {'dbar_plus_ps': statistics.mean(interior_plus),
            'dbar_minus_ps': statistics.mean(interior_minus),
            'e1_ps': statistics.mean(float(array[0]['dj_ps']) for array in arrays),
            'eN_ps': statistics.mean(float(array[-1]['dj_ps']) for array in arrays)}


def stage_predict(group, n, params):
    if params is None:
        raise ValueError('Stage model not identifiable from supplied calibration')
    if group[-1] == 'tPHL':
        nplus, nminus = (n-1)//2, (n-3)//2
    elif group[-1] == 'tPLH':
        nplus, nminus = (n-3)//2, (n-1)//2
    else:
        raise ValueError('Unknown edge')
    return params['e1_ps'] + params['eN_ps'] + nplus*params['dbar_plus_ps'] - nminus*params['dbar_minus_ps']


def affine_calibrate(observations, group, calibration_lengths):
    if len(calibration_lengths) < 2:
        return None
    ns = [float(n) for n in calibration_lengths]
    ys = [float(observations[group + (n,)]['Ddir_ps']) for n in calibration_lengths]
    nx, ny = statistics.mean(ns), statistics.mean(ys)
    slope = sum((x-nx)*(y-ny) for x, y in zip(ns, ys))/sum((x-nx)**2 for x in ns)
    return (ny - slope*nx, slope)


def classify_prediction(d):
    # Table II and S3 evaluate predicted signs, not a second observed
    # reporting-precision label. Applying B to predictions changes the score.
    return 'pMOS' if d > 0 else 'nMOS' if d < 0 else 'unresolved'


def reversal_interval(classes_by_n):
    candidates = []
    for i, lo in enumerate(LENGTHS):
        for hi in LENGTHS[i + 1:]:
            a, b = classes_by_n[lo], classes_by_n[hi]
            if a in ('pMOS', 'nMOS') and b in ('pMOS', 'nMOS') and a != b:
                candidates.append((hi-lo, lo, hi))
    return list(sorted(candidates)[0][1:]) if candidates else []


def evaluation(indexed, observations, family, calib_lengths, model):
    keys = sorted(set(k[:-1] for k in indexed if k[0] == family))
    total = correct = 0
    errors = []
    reverse_observed = reverse_correct = interval_match_all = 0
    false_positive = false_negative = 0
    full_rows = []
    for key in keys:
        params = calibrate(indexed, key, calib_lengths) if model == 'stage-derived' else affine_calibrate(observations, key, calib_lengths)
        if params is None:
            return {'identifiable': False, 'family': family, 'model': model, 'calibration_lengths': list(calib_lengths),
                    'groups': len(keys), 'sign_correct': None, 'sign_total': None, 'mae_ps': None,
                    'reversal_exact': None, 'observed_reversals': None}
        pred = {}
        observed = {}
        for n in LENGTHS:
            val = stage_predict(key, n, params) if model == 'stage-derived' else params[0] + params[1]*n
            predicted = classify_prediction(val)
            observed_class = observations[key + (n,)]['class']
            pred[n] = predicted
            observed[n] = observed_class
            full_rows.append({'family': family, 'node': key[1], 'VDD': key[2], 'temp_C': key[3], 'config': key[4], 'edge': key[5],
                              'N': n, 'calibration_lengths': ','.join(str(a) for a in calib_lengths), 'model': model,
                              'is_calibration_length': (n in calib_lengths), 'observed_Ddir_ps': observations[key+(n,)]['Ddir_ps'],
                              'predicted_Ddir_ps': val, 'observed_class': observed_class, 'predicted_sign': predicted})
            if n not in calib_lengths:
                total += 1
                correct += (predicted == observed_class)
                errors.append(abs(val - float(observations[key + (n,)]['Ddir_ps'])))
        ip, io = reversal_interval(pred), reversal_interval(observed)
        reverse_observed += bool(io)
        reverse_correct += bool(io) and ip == io
        interval_match_all += ip == io
        false_positive += bool(ip) and not bool(io)
        false_negative += not bool(ip) and bool(io)
    return {'identifiable': True, 'family': family, 'model': model, 'calibration_lengths': list(calib_lengths),
            'groups': len(keys), 'sign_correct': correct, 'sign_total': total,
            'sign_accuracy': correct/total, 'mae_ps': sum(errors)/len(errors), 'max_abs_error_ps': max(errors),
            'reversal_exact': reverse_correct, 'observed_reversals': reverse_observed,
            'full_sequence_intervals_exact_all_groups': interval_match_all,
            'false_positive_reversal_groups': false_positive,
            'false_negative_reversal_groups': false_negative,
            'predictions': full_rows}

ORDER = [(5,), (7,), (9,), (11,), (13,), (15,), (3, 5), (5, 7), (3, 5, 7), (7, 9, 11)]
FIELDS = ['topology', 'calibration_lengths', 'model', 'correct_signs', 'resolved_predictions', 'mae_ps',
          'max_abs_error_ps', 'full_sequence_interval_exact', 'observed_reversal_groups',
          'false_reversal_groups', 'input_criterion']


def sha256(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def stop(msg):
    sys.exit('STOP: ' + msg)


def load_s5(path):
    if path.lower().endswith('.zip'):
        if sha256(path) != PIN['archive_zip']:
            stop('DataPort archive SHA-256 mismatch')
        with zipfile.ZipFile(path) as z:
            if z.testzip() is not None:
                stop('archive CRC failure')
            return zip_csv(z, 'S5_campaign_endpoint_Ddir_700.csv')
    if sha256(path) != PIN['s5_csv']:
        stop('S5 CSV SHA-256 mismatch')
    return read_csv(path)


def main(stage, audit, s5, out):
    if sha256(stage) != PIN['stage'] or sha256(audit) != PIN['audit']:
        stop('stage-record SHA-256 mismatch')
    idx, _ = read_and_check_stage(stage, audit)
    observed = {path_key(r): r for r in load_s5(s5)}
    if set(idx) != set(observed):
        stop('S5 does not cover the 700 stage-record paths')
    records = []
    for family in ('FS', 'ND'):
        for lengths in ORDER:
            for model in (['stage-derived'] if len(lengths) == 1 else ['stage-derived', 'endpoint-affine']):
                r = evaluation(idx, observed, family, lengths, model)
                if not r['identifiable']:
                    stop('model not identifiable: %r' % ((family, lengths, model),))
                records.append(dict(
                    topology='NOR2' if family == 'FS' else 'NAND2',
                    calibration_lengths=','.join(map(str, lengths)), model=model,
                    correct_signs=r['sign_correct'], resolved_predictions=r['sign_total'],
                    mae_ps=format(r['mae_ps'], '.14g'), max_abs_error_ps=format(r['max_abs_error_ps'], '.14g'),
                    full_sequence_interval_exact=r['reversal_exact'],
                    observed_reversal_groups=r['observed_reversals'],
                    false_reversal_groups=r['false_positive_reversal_groups'],
                    input_criterion='PREDICTED_SIGN_VS_FROZEN_OBS_CLASS'))
    if len(records) != 28:
        stop('expected 28 rows')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(records)
    print('S15_ROWS=28 SHA256=' + sha256(out))


if __name__ == '__main__':
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) == 5 else 'S15_single_chain_calibration.csv')
