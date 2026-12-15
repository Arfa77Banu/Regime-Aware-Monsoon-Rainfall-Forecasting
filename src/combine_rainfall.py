
import xarray as xr
from pathlib import Path

# Dataset folder
data_folder = Path("dataset/raw")

# Output folder
output_folder = Path("dataset/processed")
output_folder.mkdir(parents=True, exist_ok=True)

# Find all NetCDF files
files = sorted(data_folder.glob("*.nc"))

print("Files found:", len(files))

if len(files) != 5:
    raise ValueError("Expected exactly 5 NetCDF files.")

datasets = []

try:
    for file in files:
        print("Loading:", file.name)

        ds = xr.open_dataset(file)
        datasets.append(ds)

    # Combine datasets along TIME
    combined = xr.concat(datasets, dim="TIME")

    # Sort by time
    combined = combined.sortby("TIME")

    # Check duplicate dates
    time_values = combined["TIME"].values

    if len(set(time_values.tolist())) != len(time_values):
        raise ValueError("Duplicate dates detected!")

    # Save combined dataset
    output_file = output_folder / "india_rainfall_2020_2024.nc"

    combined.to_netcdf(output_file)

    print("\nCOMBINATION SUCCESSFUL!")
    print("Total dimensions:", combined.sizes)
    print("Output file:", output_file)

finally:
    for ds in datasets:
        ds.close()
