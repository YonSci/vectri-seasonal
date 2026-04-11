import json
from pathlib import Path

def create_era5_download_nb(nb_path):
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
        "source": ["# ERA5 Temperature -- Ethiopia (walk-through)\n\n",
                   "This notebook mirrors the logic in [`docs/scripts/download_era5-temp.py`](../../scripts/download_era5-temp.py):\n\n",
                   "1. **Request** ERA5 hourly data from Copernicus CDS for a given year/month.\n",
                   "2. **Download** the hourly NetCDF.\n",
                   "3. **Compute daily summaries** (Mean for T2m, Min for mn2t, Max for mx2t).\n",
                   "4. **Merge** multiple monthly daily files into one multi-year dataset.\n\n",
                   "**Prerequisite:** You must have a working [CDS API account](https://cds.climate.copernicus.eu/how-to-api) and a `.cdsapirc` file."]
    })
    
    # 1. Imports
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 1. Imports and Setup"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["import os\n",
                   "from pathlib import Path\n",
                   "import cdsapi\n",
                   "import xarray as xr\n",
                   "import numpy as np\n",
                   "import pandas as pd\n",
                   "import matplotlib.pyplot as plt\n",
                   "\n",
                   "OUTDIR = Path(\"data/era5_notebook_demo\")\n",
                   "OUTDIR.mkdir(parents=True, exist_ok=True)\n",
                   "print(\"Output:\", OUTDIR.resolve())"]
    })
    
    # 2. CDS Request
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 2. CDS Request Helper\n\n",
                   "ERA5 requests are limited by 'cost'. We download one month at a time to remain reliable."]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["def build_request(year: int, month: int, area: list):\n",
                   "    return {\n",
                   "        'product_type': 'reanalysis',\n",
                   "        'variable': [\n",
                   "            '2m_temperature', \n",
                   "            'maximum_2m_temperature_since_previous_post_processing', \n",
                   "            'minimum_2m_temperature_since_previous_post_processing'\n",
                   "        ],\n",
                   "        'year': f'{year}',\n",
                   "        'month': f'{month:02}',\n",
                   "        'day': [f'{d:02}' for d in range(1, 32)],\n",
                   "        'time': [f'{h:02}:00' for h in range(24)],\n",
                   "        'area': area, # [N, W, S, E]\n",
                   "        'format': 'netcdf',\n",
                   "    }\n",
                   "\n",
                   "# Ethiopia Bounding Box\n",
                   "AREA_ETH = [15, 33, 3, 48]\n",
                   "YEAR, MONTH = 2020, 1\n",
                   "req = build_request(YEAR, MONTH, AREA_ETH)\n",
                   "print(f\"Request for {YEAR}-{MONTH:02} created.\")"]
    })
    
    # 3. Download
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 3. Download Hourly Data"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["hourly_nc = OUTDIR / f\"era5_hourly_{YEAR}_{MONTH:02}.nc\"\n",
                   "if not hourly_nc.exists():\n",
                   "    c = cdsapi.Client()\n",
                   "    print(\"Requesting from CDS... (this may take several minutes)\")\n",
                   "    c.retrieve('reanalysis-era5-single-levels', req, hourly_nc)\n",
                   "else:\n",
                   "    print(\"File already exists.\")"]
    })
    
    # 4. Processing
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 4. Processing: Hourly to Daily\n\n",
                   "We aggregate T2m (Mean), mx2t (Max), and mn2t (Min)."]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["ds = xr.open_dataset(hourly_nc)\n",
                   "# Handle potential 'valid_time' vs 'time' naming mismatch in some CDS versions\n",
                   "if 'valid_time' in ds.coords: ds = ds.rename({'valid_time': 'time'})\n",
                   "\n",
                   "print(\"Hourly variables:\", list(ds.data_vars))\n",
                   "\n",
                   "# Aggregate\n",
                   "ds_daily = xr.Dataset()\n",
                   "if 't2m' in ds: ds_daily['t2m'] = ds['t2m'].resample(time='1D').mean()\n",
                   "if 'mx2t' in ds: ds_daily['mx2t'] = ds['mx2t'].resample(time='1D').max()\n",
                   "if 'mn2t' in ds: ds_daily['mn2t'] = ds['mn2t'].resample(time='1D').min()\n",
                   "\n",
                   "# Optional: Convert to Celsius\n",
                   "ds_daily = ds_daily - 273.15\n",
                   "for v in ds_daily.data_vars: ds_daily[v].attrs['units'] = 'degC'\n",
                   "\n",
                   "print(\"Daily dataset:\")\n",
                   "print(ds_daily)"]
    })
    
    # 5. Save and Plot
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 5. Save and Sanity Plot"]
    })
    nb["cells"].append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": ["daily_nc = OUTDIR / f\"era5_daily_{YEAR}_{MONTH:02}.nc\"\n",
                   "ds_daily.to_netcdf(daily_nc)\n",
                   "print(f\"Saved daily summary to {daily_nc}\")\n",
                   "\n",
                   "# Quick map of Mean Temperature\n",
                   "ds_daily['t2m'].mean(dim='time').plot(figsize=(8, 5), cmap='RdYlBu_r')\n",
                   "plt.title(f\"Mean 2m Temp (°C) -- ERA5 {YEAR}-{MONTH:02} Ethiopia\")\n",
                   "plt.show()"]
    })
    
    # 6. Merge
    nb["cells"].append({
        "cell_type": "markdown",
        "metadata": {},
        "source": ["## 6. Multi-year Merge\n\n",
                   "To merge multiple years, you would iterate the steps above and use `xr.open_mfdataset` on the daily files."]
    })
    
    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
    print(f"Created {nb_path}")

if __name__ == "__main__":
    create_era5_download_nb(Path("docs/day6/notebooks/07_download_era5_temp_ethiopia.ipynb"))
