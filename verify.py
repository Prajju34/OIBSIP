"""Run with python verify.py. Only Python's standard library is needed."""
from pathlib import Path
import json
import csv
import hashlib
import math

ROOT = Path(__file__).resolve().parent
sales, seg, clean = [ROOT / ('DataAnalytics-L1-' + name) for name in
                     ('EDARetailSales', 'CustomerSegmentation', 'CleaningData')]


def rows(folder, name):
    with (folder / 'outputs' / (name + '.csv')).open(encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file))


def total(records, field):
    return math.fsum(float(r[field]) for r in records)


def same(a, b, tolerance=0.005):
    assert math.isclose(a, b, abs_tol=tolerance, rel_tol=1e-10), (a, b)


def check():
    for i, path in enumerate([sales, seg, clean], 1):
        notebook = json.loads((path / f'PrajwalSunilkumarMali_Task{i}.ipynb').read_text(encoding='utf-8'))
        cells = [c for c in notebook['cells'] if c['cell_type'] == 'code']
        assert cells and all(c['execution_count'] for c in cells)
        assert not any(o['output_type'] == 'error' for c in cells for o in c['outputs'])
        assert (path / 'README.md').is_file() and list((path / 'outputs').glob('*.png'))
    print('PASS  Three executed notebooks, charts and READMEs')
    data = (clean / 'outputs' / 'cleaned_sales.csv').read_bytes().replace(b'\r\n', b'\n')
    assert data == (sales / 'data' / 'cleaned_sales.csv').read_bytes().replace(b'\r\n', b'\n')
    assert hashlib.sha256(data).hexdigest() == 'f2eb0d72cd23a66240506f07ebb06a4df13f5b618f69001cb485922dad0a71a2'
    table = rows(clean, 'cleaned_sales')
    assert len(table) == len({r['line_id'] for r in table}) == 28786
    assert all(all(r.values()) for r in table)
    assert len(table) + len(rows(clean, 'quarantine')) + 140 == 28958
    print('PASS  Original AdventureWorks lines recovered exactly')
    revenue = total(table, 'sales_usd')
    same(revenue, 8802690.07)
    for name, count in [('monthly', 12), ('quarterly', 4), ('category', 3), ('product_ranking', 102)]:
        result = rows(sales, name)
        assert len(result) == count
        same(total(result, 'revenue'), revenue)
    for name in ('age_groups', 'gender'):
        same(total(rows(sales, name), 'buyers'), 10626)
    same(total(rows(sales, 'basket'), 'orders'), 5295)
    print('PASS  Revenue, products, demographic counts and order baskets')
    customers = rows(seg, 'customer_segments')
    assert len(customers) == len({r['CustomerID'] for r in customers}) == 4334
    assert total(customers, 'frequency') == 18402
    same(total(customers, 'monetary'), 8761066.65)
    fits = rows(seg, 'k_diagnostics')
    profiles = rows(seg, 'profiles')
    assert len(profiles) == int(max(fits, key=lambda r: float(r['gap']))['k']) == 3
    for profile in profiles:
        group = [c for c in customers if c['segment'] == profile['segment']]
        assert len(group) == int(profile['customers'])
        same(total(group, 'monetary'), float(profile['spend_gbp']))
    same(total(profiles, 'spend_pct'), 100)
    assert total(profiles, 'customers') == len(customers)
    print('PASS  Invoice count, RFM groups and gross spend reconcile')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without the -O flag to enable checks.')
    check()
