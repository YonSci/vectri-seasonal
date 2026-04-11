import json
from pathlib import Path

def create_era5_qc_notebook(nb_path):
    nb = {
        "cells": [],
        "metadata": {
            "kernelspec": {
                "display_name": "vec-env",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.13.12"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }
    
    # Title
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["# Section 4 -- ERA5 Temperature ingestion and QC\n\n", 
                   "Lesson: [07-era5-temp-ingestion-qc.md](../07-era5-temp-ingestion-qc.md)\n",
                   "**Cell 0** sets the working directory to the repository root automatically."]
    })
    
    # Cell 0: Set root
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["import os\n",
                   "from pathlib import Path\n",
                   "\n",
                   "_search = Path.cwd()\n",
                   "repo_root = None\n",
                   "for _ in range(8):\n",
                   "    if (_search / 'mkdocs.yml').exists():\n",
                   "        repo_root = _search\n",
                   "        break\n",
                   "    _search = _search.parent\n",
                   "\n",
                   "if repo_root is None:\n",
                   "    raise RuntimeError(\"Could not locate the repository root.\")\n",
                   "\n",
                   "os.chdir(repo_root)\n",
                   "print(f\"Working directory: {Path.cwd()}\")"]
    })
    
    # Setup
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## Setup -- imports and paths"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["from pathlib import Path\n",
                   "import numpy as np\n",
                   "import xarray as xr\n",
                   "import pandas as pd\n",
                   "import matplotlib.pyplot as plt\n",
                   "\n",
                   "# Inputs\n",
                   "# Path to your merged ERA5 temperature file (from download_era5-temp.py)\n",
                   "PATH_IN = Path(\"data/raw/era5/era5_temp_daily_1993_2024.nc\")\n",
                   "PATH_MASK = Path(\"data/ancillary/grid_mask/ethiopia_target_grid_mask.nc\")\n",
                   "\n",
                   "# Outputs\n",
                   "PROC_DIR = Path(\"data/processed/era5\")\n",
                   "PROC_DIR.mkdir(parents=True, exist_ok=True)\n",
                   "\n",
                   "print(f\"PATH_IN exists: {PATH_IN.exists()}\")\n",
                   "print(f\"PATH_MASK exists: {PATH_MASK.exists()}\")"]
    })
    
    # Load and Standardize
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 1. Load and Standardize variable names"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["ds = xr.open_dataset(PATH_IN)\n",
                   "\n",
                   "# Standardize coordinate names to lat/lon\n",
                   "rename_coords = {}\n",
                   "if \"latitude\" in ds.coords: rename_coords[\"latitude\"] = \"lat\"\n",
                   "if \"longitude\" in ds.coords: rename_coords[\"longitude\"] = \"lon\"\n",
                   "if rename_coords:\n",
                   "    ds = ds.rename(rename_coords)\n",
                   "\n",
                   "# Standardize variable names if needed\n",
                   "# Expected names: t2m (mean), mn2t (min), mx2t (max)\n",
                   "# We might want to rename mn2t/mx2t to tmin/tmax for easier use\n",
                   "rename_vars = {}\n",
                   "if \"mn2t\" in ds: rename_vars[\"mn2t\" ] = \"tmin\"\n",
                   "if \"mx2t\" in ds: rename_vars[\"mx2t\" ] = \"tmax\"\n",
                   "if rename_vars:\n",
                   "    ds = ds.rename(rename_vars)\n",
                   "\n",
                   "print(\"Dataset standard names:\")\n",
                   "print(ds)"]
    })
    
    # Temporal QA
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 2. Temporal QA -- missing days and duplicates"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["tidx = ds.indexes[\"time\"]\n",
                   "dups = tidx.duplicated().sum()\n",
                   "print(f\"Duplicates: {dups}\")\n",
                   "\n",
                   "tmin, tmax = pd.Timestamp(ds.time.values.min()), pd.Timestamp(ds.time.values.max())\n",
                   "full = pd.date_range(tmin, tmax, freq=\"D\")\n",
                   "actual = pd.to_datetime(ds.time.values)\n",
                   "missing = full.difference(actual)\n",
                   "\n",
                   "print(f\"Time range : {tmin.date()} -- {tmax.date()}\")\n",
                   "print(f\"Missing days: {len(missing)}\")\n",
                   "if len(missing) > 0:\n",
                   "    print(missing[:10])"]
    })
    
    # Regridding
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 3. Regrid to CHIRPS Ethiopia grid and apply mask"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["mask_ds = xr.open_dataset(PATH_MASK)\n",
                   "mask = mask_ds[\"land_mask\"]\n",
                   "\n",
                   "# Target coordinates from mask\n",
                   "target_lat = mask.lat.values\n",
                   "target_lon = mask.lon.values\n",
                   "\n",
                   "print(\"Regridding and masking temperature variables...\")\n",
                   "# bilinear interpolation to the exact CHIRPS grid\n",
                   "ds_regrid = ds.interp(lat=target_lat, lon=target_lon, method=\"linear\")\n",
                   "\n",
                   "# Apply land mask\n",
                   "ds_masked = ds_regrid.where(mask > 0)\n",
                   "\n",
                   "print(\"After regridding and masking:\")\n",
                   "print(ds_masked)"]
    })
    
    # Split
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 4. Historical Split Design (Calibration/Validation)"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["def split_periods(ds_in):\n",
                   "    return {\n",
                   "        \"cal\": ds_in.sel(time=slice(\"1993-01-01\", \"2016-12-31\")),\n",
                   "        \"val\": ds_in.sel(time=slice(\"2017-01-01\", \"2025-12-31\")),\n",
                   "    }\n",
                   "\n",
                   "parts = split_periods(ds_masked)\n",
                   "for k, sub in parts.items():\n",
                   "    print(f\"Period {k:3}: {len(sub.time):6} daily steps\")"]
    })
    
    # VECTRI
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 5. VECTRI Preparation & Formatting\n\n",
                   "VECTRI expects:\n",
                   "- Variables: `t2m` (mean), `tmin`, `tmax` (or specific IDs)\n",
                   "- Coordinate names: `latitude`, `longitude`\n",
                   "- FillValue: `-32767.0`"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["def prepare_for_vectri(ds_in):\n",
                   "    ds_v = ds_in.copy()\n",
                   "    \n",
                   "    # Rename back to full names for VECTRI\n",
                   "    ds_v = ds_v.rename({\"lat\": \"latitude\", \"lon\": \"longitude\"})\n",
                   "    \n",
                   "    # Ensure attributes\n",
                   "    for v in [\"t2m\", \"tmin\", \"tmax\"]:\n",
                   "        if v in ds_v:\n",
                   "            ds_v[v].attrs.update({\"units\": \"degC\", \"missing_value\": -32767.0})\n",
                   "            \n",
                   "    return ds_v\n",
                   "\n",
                   "# Define encoding\n",
                   "encoding = {\n",
                   "    v: {\"dtype\": \"float32\", \"_FillValue\": -32767.0, \"zlib\": True, \"complevel\": 3} \n",
                   "    for v in [\"t2m\", \"tmin\", \"tmax\"] if v in ds_masked\n",
                   "}\n",
                   "encoding[\"time\"] = {\"dtype\": \"float64\", \"units\": \"hours since 1900-01-01 00:00:00.0\"}\n",
                   "\n",
                   "# Save VECTRI ready calibration set\n",
                   "cal_vectri = prepare_for_vectri(parts[\"cal\"])\n",
                   "cal_path = PROC_DIR / \"era5_ethiopia_cal_vectri.nc\"\n",
                   "cal_vectri.to_netcdf(cal_path, encoding=encoding)\n",
                   "print(f\"Saved: {cal_path}\")"]
    })
    
    # Diagnostics
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 6. Diagnostics -- Annual Cycle & Maps"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["# Domain mean annual cycle\n",
                   "clim = ds_masked.groupby(\"time.dayofyear\").mean(\"time\")\n",
                   "\n",
                   "fig, ax = plt.subplots(figsize=(10, 5))\n",
                   "clim[\"t2m\"].mean([\"lat\", \"lon\"]).plot(ax=ax, label=\"Mean T2m\")\n",
                   "clim[\"tmin\"].mean([\"lat\", \"lon\"]).plot(ax=ax, label=\"Min T2m\", ls=\"--\")\n",
                   "clim[\"tmax\"].mean([\"lat\", \"lon\"]).plot(ax=ax, label=\"Max T2m\", ls=\":\")\n",
                   "ax.set_title(\"Ethiopia Domain Mean Annual Temperature Cycle (ERA5)\")\n",
                   "ax.legend()\n",
                   "plt.show()"]
    })
    
    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
    print(f"Created {nb_path}")

if __name__ == "__main__":
    create_era5_qc_notebook(Path("docs/day6/notebooks/07_era5_temp_ingestion_qc.ipynb"))
