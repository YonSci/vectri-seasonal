import json
import pathlib

replacements = {
    '\u2192': '->',  '\u2190': '<-',
    '\u2014': '--',  '\u2013': '-',
    '\u2265': '>=',  '\u2264': '<=',
    '\u2713': 'OK',  '\u2717': 'FAIL',
    '\u26a0\ufe0f': 'WARNING',
    '\u26a0': 'WARNING',
    '\u2705': '[x]', '\u274c': '[!]',
    '\u00b0': 'deg',
}

def clean_notebook(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for cell in data.get('cells', []):
        # 1. Clear outputs
        if 'outputs' in cell:
            cell['outputs'] = []
        # 2. Reset execution count
        if 'execution_count' in cell:
            cell['execution_count'] = None
        # 3. Strip non-ASCII from source
        if 'source' in cell:
            new_src = []
            for line in cell['source']:
                new_line = line
                for bad, good in replacements.items():
                    new_line = new_line.replace(bad, good)
                # Final check for any remaining non-ASCII
                new_line = ''.join([c if ord(c) < 128 else '?' for c in new_line])
                new_src.append(new_line)
            cell['source'] = new_src

    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

nb_dir = pathlib.Path('docs/day6/notebooks')
for p in nb_dir.glob('*.ipynb'):
    try:
        clean_notebook(p)
        print(f"Cleaned {p.name}")
    except Exception as e:
        print(f"Failed {p.name}: {e}")
