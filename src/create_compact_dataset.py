
import xarray as xr
from pathlib import Path

input_file = Path(
    "dataset/processed/india_monsoon_rainfall_2020_2024.nc"
)

output_file = Path(
    "dataset/processed/india_monsoon_rainfall_compact_2020_2024.nc"
)

print("Loading monsoon dataset...")

ds = xr.open_dataset(input_file)
rain = ds["RAINFALL"]

# Find grid cells with valid observations on every monsoon day
stable_mask = rain.notnull().all(dim="TIME")

print("Selecting consistently valid grid cells...")

# Convert the two-dimensional spatial grid into individual grid cells
stacked_rain = rain.stack(
    GRID_CELL=("LATITUDE", "LONGITUDE")
)

stacked_mask = stable_mask.stack(
    GRID_CELL=("LATITUDE", "LONGITUDE")
)

# Keep only consistently valid grid cells
compact_rain = stacked_rain.isel(
    GRID_CELL=stacked_mask.values
)

# Convert GRID_CELL index into latitude and longitude coordinates
compact_rain = compact_rain.reset_index("GRID_CELL")

compact_ds = compact_rain.to_dataset(name="RAINFALL")

compact_ds.attrs["description"] = (
    "Compact IMD monsoon rainfall observations, "
    "June-September 2020-2024"
)

print("Saving compact dataset...")

compact_ds.to_netcdf(output_file)

print("\n========== COMPACT DATASET SUMMARY ==========")
print(compact_ds)
print("Total days:", compact_ds.sizes["TIME"])
print("Grid cells:", compact_ds.sizes["GRID_CELL"])
print(
    "Missing values:",
    int(compact_ds["RAINFALL"].isnull().sum().values)
)
print("Output:", output_file)
print("\nCOMPACT DATASET CREATED SUCCESSFULLY!")

compact_ds.close()
ds.close()
