import json
from pathlib import Path

def add_vectri_section(nb_path):
    print(f"Adding VECTRI section to {nb_path}...")
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    # Define the new cells
    md_cell = {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "## 6. VECTRI-ready Formatting\n",
            "\n",
            "This section standardizes the dataset to match VECTRI requirements (specifically the `example_sys5.nc` pattern):\n",
            "- Variable: `precip` -> `tp` (Total Precipitation)\n",
            "- Coordinates: `lat`/`lon` -> `latitude`/`longitude`\n",
            "- Time Encoding: `double` precision with units `hours since 1900-01-01`\n",
            "- Fill Value: `-32767.0`"
        ]
    }
    
    code_cell = {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [
            "def prepare_for_vectri(ds_in):\n",
            "    \"\"\"\n",
            "    Standardizes a dataset to match the VECTRI 'example_sys5.nc' structure:\n",
            "    - Renames 'precip' to 'tp'\n",
            "    - Renames 'lat/lon' to 'latitude/longitude'\n",
            "    - Standardizes all metadata attributes\n",
            "    \"\"\"\n",
            "    ds_v = ds_in.copy()\n",
            "    \n",
            "    # 1. Rename variable to 'tp'\n",
            "    if \"precip\" in ds_v.data_vars:\n",
            "        ds_v = ds_v.rename({\"precip\": \"tp\"})\n",
            "        ds_v[\"tp\"].attrs.update({\n",
            "            \"long_name\": \"Total precipitation\",\n",
            "            \"units\": \"mm/day\"\n",
            "        })\n",
            "    \n",
            "    # 2. Rename coordinates to full names\n",
            "    rename_dict = {}\n",
            "    if \"lat\" in ds_v.coords: rename_dict[\"lat\"] = \"latitude\"\n",
            "    if \"lon\" in ds_v.coords: rename_dict[\"lon\"] = \"longitude\"\n",
            "    if rename_dict:\n",
            "        ds_v = ds_v.rename(rename_dict)\n",
            "    \n",
            "    # 3. Standardize Coordinate Attributes\n",
            "    ds_v[\"latitude\"].attrs.update({\n",
            "        \"standard_name\": \"latitude\",\n",
            "        \"long_name\": \"latitude\",\n",
            "        \"units\": \"degrees_north\",\n",
            "        \"axis\": \"Y\"\n",
            "    })\n",
            "    ds_v[\"longitude\"].attrs.update({\n",
            "        \"standard_name\": \"longitude\",\n",
            "        \"long_name\": \"longitude\",\n",
            "        \"units\": \"degrees_east\",\n",
            "        \"axis\": \"X\"\n",
            "    })\n",
            "    ds_v[\"time\"].attrs.update({\n",
            "        \"standard_name\": \"time\",\n",
            "        \"long_name\": \"time\",\n",
            "        \"axis\": \"T\"\n",
            "    })\n",
            "    \n",
            "    return ds_v\n",
            "\n",
            "# Define VECTRI-compatible encoding\n",
            "vectri_encoding = {\n",
            "    \"tp\": {\n",
            "        \"dtype\": \"float32\",\n",
            "        \"_FillValue\": -32767.0,\n",
            "        \"missing_value\": -32767.0,\n",
            "        \"zlib\": True,\n",
            "        \"complevel\": 3\n",
            "    },\n",
            "    \"time\": {\n",
            "        \"dtype\": \"float64\",\n",
            "        \"units\": \"hours since 1900-01-01 00:00:00.0\",\n",
            "        \"calendar\": \"standard\"\n",
            "    },\n",
            "    \"latitude\": {\"dtype\": \"float32\"},\n",
            "    \"longitude\": {\"dtype\": \"float32\"}\n",
            "}\n",
            "\n",
            "# Apply formatting and save VECTRI subsets\n",
            "print(\"--- Formatting and saving VECTRI-ready datasets ---\")\n",
            "for period, sub_ds in parts.items():\n",
            "    if len(sub_ds.time) == 0: continue\n",
            "    \n",
            "    v_ds = prepare_for_vectri(sub_ds)\n",
            "    tmin_v = pd.Timestamp(v_ds.time.values[0]).strftime(\"%Y%m%d\")\n",
            "    tmax_v = pd.Timestamp(v_ds.time.values[-1]).strftime(\"%Y%m%d\")\n",
            "    \n",
            "    v_path = OUT_DIR / f\"chirps_ethiopia_{period}_vectri_{tmin_v}_{tmax_v}.nc\"\n",
            "    v_ds.to_netcdf(v_path, encoding=vectri_encoding)\n",
            "    print(f\"  {period:3} : Saved to {v_path.name}\")"
        ]
    }
    
    # Append the cells
    nb['cells'].append(md_cell)
    nb['cells'].append(code_cell)
    
    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)
    print("Successfully updated notebook.")

if __name__ == "__main__":
    nb_std = Path(r"docs/day6/notebooks/05_observational_standardization_vectri.ipynb")
    if nb_std.exists():
        add_vectri_section(nb_std)
