"""
Simple A/B test analysis helpers.
Usage examples:
python ab_test_analysis.py --csv DATA/events_clean.csv --success purchase --group-col group
or when no group column exists, assign groups by hashing visitorid:
python ab_test_analysis.py --csv DATA/events_clean.csv --success purchase --assign-by visitorid --ratio 0.5

The script computes conversion rates per group and a two-sided z-test for proportions.
"""
import argparse
import hashlib
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.stats import norm
from math import ceil


def assign_groups_by_hash(df, id_col='visitorid', ratio=0.5, seed=0):
    """Assigns A/B groups by hashing the id_col so assignment is deterministic.
    Returns a Series of 'A' or 'B'.
    ratio = fraction assigned to 'A'.
    """
    def to_group(val):
        h = hashlib.md5(str(val).encode('utf-8') + str(seed).encode('utf-8')).hexdigest()
        num = int(h[:8], 16)
        return 'A' if (num / 0xFFFFFFFF) < ratio else 'B'
    return df[id_col].apply(to_group)


def compute_conversion(df, group_col='ab_group', success_events=None, event_col='event', visitor_col='visitorid'):
    """Compute conversion counts and rates per group.
    success_events: list of event names that count as success (e.g. ['purchase']).
    Returns dict with stats and z-test result.
    """
    if success_events is None:
        success_events = ['purchase', 'order', 'buy']

    groups = df[group_col].dropna().unique()
    results = {}
    for g in groups:
        grp = df[df[group_col] == g]
        # consider unique visitors for conversion numerator/denominator
        total_visitors = grp[visitor_col].nunique() if visitor_col in grp.columns else len(grp)
        # success visitors
        success_mask = grp[event_col].isin(success_events) if event_col in grp.columns else pd.Series(False, index=grp.index)
        success_visitors = grp.loc[success_mask, visitor_col].nunique() if visitor_col in grp.columns else success_mask.sum()
        rate = success_visitors / total_visitors if total_visitors > 0 else np.nan
        results[g] = {'n': total_visitors, 'success': int(success_visitors), 'rate': float(rate)}

    # require exactly two groups for z-test
    if len(results) != 2:
        zres = None
    else:
        (g1, g2) = list(results.keys())
        n1 = results[g1]['n']; x1 = results[g1]['success']
        n2 = results[g2]['n']; x2 = results[g2]['success']
        p1 = x1 / n1 if n1>0 else 0
        p2 = x2 / n2 if n2>0 else 0
        p_pool = (x1 + x2) / (n1 + n2) if (n1 + n2) > 0 else 0
        se = np.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2)) if (n1>0 and n2>0) else np.nan
        z = (p1 - p2) / se if se and se>0 else np.nan
        p_value_two_sided = 2 * norm.sf(abs(z)) if not np.isnan(z) else np.nan
        # one-sided p-values
        p_value_one_sided = norm.sf(z) if not np.isnan(z) else np.nan
        zres = {
            'z': float(z) if not np.isnan(z) else None,
            'p_value_two_sided': float(p_value_two_sided) if not np.isnan(p_value_two_sided) else None,
            'p_value_one_sided': float(p_value_one_sided) if not np.isnan(p_value_one_sided) else None,
            'group1': g1, 'group2': g2,
            'p1': p1, 'p2': p2, 'delta': p2-p1
        }

    return {'groups': results, 'z_test': zres}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--csv', required=True, help='Path to events CSV')
    p.add_argument('--group-col', default=None, help='Existing column with group labels (A/B)')
    p.add_argument('--assign-by', default='visitorid', help='Column to hash for deterministic assignment when no group-col')
    p.add_argument('--ratio', type=float, default=0.5, help='Fraction assigned to group A when assigning')
    p.add_argument('--success', default='purchase', help='Event name that counts as success (purchase)')
    p.add_argument('--event-col', default='event', help='Name of event column')
    p.add_argument('--visitor-col', default='visitorid', help='Visitor identifier column')
    p.add_argument('--seed', type=int, default=0, help='Seed for hashing when assigning')
    p.add_argument('--calc-sample-size', action='store_true', help='Calculate sample size per group and exit (requires --p1 and --p2)')
    p.add_argument('--p1', type=float, default=None, help='Baseline conversion rate for sample size calc (e.g. 0.05)')
    p.add_argument('--p2', type=float, default=None, help='Target conversion rate for sample size calc (e.g. 0.06)')
    p.add_argument('--alpha', type=float, default=0.05, help='Significance level for sample size')
    p.add_argument('--power', type=float, default=0.8, help='Statistical power for sample size')
    args = p.parse_args()

    path = Path(args.csv)
    if not path.exists():
        print('CSV not found:', path)
        return
    df = pd.read_csv(path)

    # ensure visitor col exists
    if args.visitor_col not in df.columns:
        print(f"Warning: visitor column '{args.visitor_col}' not found. Using row-level counts.")

    if args.group_col and args.group_col in df.columns:
        df['ab_group'] = df[args.group_col]
    else:
        if args.assign_by not in df.columns:
            print(f"assign-by column '{args.assign_by}' not found; assigning by row index.")
            df['__tmpid'] = df.index
            df['ab_group'] = assign_groups_by_hash(df, id_col='__tmpid', ratio=args.ratio, seed=args.seed)
        else:
            df['ab_group'] = assign_groups_by_hash(df, id_col=args.assign_by, ratio=args.ratio, seed=args.seed)

    res = compute_conversion(df, group_col='ab_group', success_events=[args.success], event_col=args.event_col, visitor_col=args.visitor_col)
    print('Groups:')
    for g,info in res['groups'].items():
        print(f" {g}: n={info['n']}, success={info['success']}, rate={info['rate']:.4f}")
    print('\nZ-test:')
    print(res['z_test'])

    # optional sample size calculation
    if args.calc_sample_size:
        if args.p1 is None or args.p2 is None:
            print('To calculate sample size provide --p1 and --p2 (absolute rates, e.g. 0.05 0.06)')
        else:
            n = sample_size_proportions(args.p1, args.p2, alpha=args.alpha, power=args.power)
            print(f"Estimated sample size per group: {n} (alpha={args.alpha}, power={args.power})")

if __name__ == '__main__':
    main()


def sample_size_proportions(p1, p2, alpha=0.05, power=0.8):
    """Approximate required sample size per group for comparing two proportions (two-sided)
    using normal approximation.
    p1: baseline conversion (e.g. 0.05)
    p2: target conversion (e.g. 0.06)
    returns integer n per group
    """
    # pooled proportion for variance term
    p_bar = (p1 + p2) / 2.0
    z_alpha = norm.ppf(1 - alpha/2)
    z_beta = norm.ppf(power)
    delta = abs(p2 - p1)
    if delta == 0:
        return None
    se_term = (2 * p_bar * (1 - p_bar))
    var_term = (p1 * (1 - p1) + p2 * (1 - p2))
    n = ((z_alpha * (se_term ** 0.5) + z_beta * (var_term ** 0.5)) ** 2) / (delta ** 2)
    return int(ceil(n))
