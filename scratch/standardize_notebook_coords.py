import json
import os
from pathlib import Path

def standardize_notebook(nb_path):
    print(f"Processing {nb_path}...")
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    modified = False
    for cell in nb['cells']:
        if cell['cell_type'] == 'code':
            source = "".join(cell['source'])
            
            # Target 1: The loading and standardization cell in 03_chirps_ingestion_qc
            if 'ds = xr.open_dataset(PATH_IN)' in source and 'ds.rename({precip_var: "precip"})' in source:
                print("  Updating loading cell in 03_chirps_ingestion_qc...")
                old_code = 'ds = ds.rename({precip_var: "precip"})'
                new_code = (
                    '# Standardize variable name and coordinate names (lat/lon)\n'
                    'rename_dict = {precip_var: "precip"}\n'
                    'if "latitude" in ds.coords: rename_dict["latitude"] = "lat"\n'
                    'if "longitude" in ds.coords: rename_dict["longitude"] = "lon"\n'
                    'ds = ds.rename(rename_dict)'
                )
                source = source.replace(old_code, new_code)
                modified = True
            
            # Target 1b: Loading in 02_chirps_open_dataset
            elif 'xr.open_dataset(path, engine="netcdf4")' in source and 'rename' not in source:
                print("  Updating loading cell in 02_chirps_open_dataset...")
                old_code = 'chirps_1993_2024_p25 = xr.open_dataset(path, engine="netcdf4")'
                new_code = (
                    'ds = xr.open_dataset(path, engine="netcdf4")\n'
                    '# Standardize coordinate names to lat/lon\n'
                    'rename_dict = {}\n'
                    'if "latitude" in ds.coords: rename_dict["latitude"] = "lat"\n'
                    'if "longitude" in ds.coords: rename_dict["longitude"] = "lon"\n'
                    'if rename_dict:\n'
                    '    ds = ds.rename(rename_dict)\n'
                    'chirps_1993_2024_p25 = ds'
                )
                source = source.replace(old_code, new_code)
                modified = True
            
            # Target 2: The redundant coordinate renaming in 03_chirps_ingestion_qc
            if 'lat_name = "lat" if "lat" in ds.dims else "latitude"' in source and 'ds.rename({lat_name: "lat", lon_name: "lon"})' in source:
                print("  Removing redundant coordinate renaming block...")
                # We want to remove the block that re-renames it if it exists.
                import re
                redundant_block_pattern = r'lat_name = "lat" if "lat" in ds\.dims else "latitude"\s+lon_name = "lon" if "lon" in ds\.dims else "longitude"\s+if lat_name != "lat":\s+ds = ds\.rename\(\{lat_name: "lat", lon_name: "lon"\}\)'
                new_source = re.sub(redundant_block_pattern, '', source)
                if new_source != source:
                    source = new_source
                    modified = True

            # Target 3: Just general xr.open_dataset calls that might need standardization
            # We look for places where ds = xr.open_dataset(...) is called and latitude/longitude might be present.
            # But let's stick to the specific ones to avoid collateral damage.

            if modified:
                # Convert back to list of lines with newlines
                cell['source'] = [line + '\n' for line in source.split('\n')]
                # Remove extra trailing empty line if it was created
                if cell['source'][-1] == '\n':
                    cell['source'].pop()
                else:
                    cell['source'][-1] = cell['source'][-1].rstrip('\n')

    if modified:
        with open(nb_path, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=2)
        print(f"  Successfully modified {nb_path}")
    else:
        print(f"  No changes needed for {nb_path}")

if __name__ == "__main__":
    nb_qc = Path(r"docs/day6/notebooks/03_chirps_ingestion_qc.ipynb")
    if nb_qc.exists():
        standardize_notebook(nb_qc)
    
    # Check 02_chirps_open_dataset.ipynb
    nb_open = Path(r"docs/day6/notebooks/02_chirps_open_dataset.ipynb")
    if nb_open.exists():
        standardize_notebook(nb_open)
    
    # Check 05_observational_standardization_vectri.ipynb
    nb_std = Path(r"docs/day6/notebooks/05_observational_standardization_vectri.ipynb")
    if nb_std.exists():
        standardize_notebook(nb_std)
