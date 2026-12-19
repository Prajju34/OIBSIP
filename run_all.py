"""Run the supplied notebook cells in fresh Python processes and refresh PNG/CSV outputs."""
from pathlib import Path
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TASKS = {3: 'CleaningData', 1: 'EDARetailSales', 2: 'CustomerSegmentation'}


def run_task(number):
    path = ROOT / ('DataAnalytics-L1-' + TASKS[number])
    os.chdir(path)
    os.environ['MPLBACKEND'] = 'Agg'
    os.environ['OMP_NUM_THREADS'] = '1'
    import matplotlib.pyplot as plt
    # save() still writes each chart to disk. This runner has no interactive window.
    plt.show = lambda: None
    book = path / f'PrajwalSunilkumarMali_Task{number}.ipynb'
    data = json.loads(book.read_text(encoding='utf-8'))
    scope = {'__name__': '__main__'}
    for i, cell in enumerate(data['cells']):
        source = ''.join(cell['source'])
        if cell['cell_type'] == 'markdown' and source.startswith('## '):
            print('\n' + source.splitlines()[0][3:], flush=True)
        if cell['cell_type'] == 'code':
            exec(compile(source, f'{book.name} cell {i+1}', 'exec'), scope)
    print(f'Outputs saved in {path.name}/outputs', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable validation.')
    if len(sys.argv) > 1:
        run_task(int(sys.argv[1]))
    else:
        for number in TASKS:
            print(f'\n--- Task {number} / {TASKS[number]} ---', flush=True)
            subprocess.run([sys.executable, str(Path(__file__).resolve()), str(number)], check=True)
        subprocess.run([sys.executable, str(ROOT / 'verify.py')], check=True)
