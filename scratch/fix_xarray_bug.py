import json
import pathlib

def fix_xarray_bug(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    changed = False
    for cell in data.get('cells', []):
        if cell['cell_type'] == 'code':
            new_src = []
            for line in cell.get('source', []):
                new_line = line
                # Fix high-precision check
                if 'np.abs(ds["precip"]) < FILL_TOL' in line:
                    new_line = line.replace('np.abs(ds["precip"]) < FILL_TOL', 'np.abs(ds["precip"].values) < FILL_TOL')
                    changed = True
                # Fix negative/extreme check
                if 'neg     = int((p < 0).sum())' in line:
                    new_line = line.replace('neg     = int((p < 0).sum())', 'neg     = int(np.nansum(ds["precip"].values < 0))')
                    changed = True
                if 'extreme = int((p > thr).sum())' in line:
                    new_line = line.replace('extreme = int((p > thr).sum())', 'extreme = int(np.nansum(ds["precip"].values > thr))')
                    changed = True
                # Fix mask application if needed
                if 'ds["precip"] = p.where(p >= 0)' in line:
                    new_line = line.replace('ds["precip"] = p.where(p >= 0)', 'ds["precip"] = ds["precip"].where(ds["precip"].values >= 0)')
                    changed = True
                
                new_src.append(new_line)
            cell['source'] = new_src

    if changed:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    return False

nb_dir = pathlib.Path('docs/day6/notebooks')
for p in nb_dir.glob('*.ipynb'):
    if fix_xarray_bug(p):
        print(f"Fixed xarray bug in {p.name}")
