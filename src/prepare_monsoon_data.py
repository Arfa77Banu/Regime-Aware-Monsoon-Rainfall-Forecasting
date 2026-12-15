
import xarray as xr
from pathlib import Path

input_file = Path("dataset/processed/india_rainfall_2020_2024.nc")
output_folder = Path("dataset/processed")
output_folder.mkdir(parents=True, exist_ok=True)

print("Loading combined rainfall dataset...")

ds = xr.open_dataset(input_file)
rain = ds["RAINFALL"]

# Identify grid cells with valid observations on every day
print("Identifying consistently valid grid cells...")

stable_mask = rain.notnull().all(dim="TIME")

print(
    "Consistently valid grid cells:",
    int(stable_mask.sum().values)
)

# Select June, July, August and September
print("Extracting monsoon months...")

monsoon = ds.sel(
    TIME=ds["TIME"].dt.month.isin([6, 7, 8, 9])
)

# Keep only consistently valid grid cells
monsoon_rain = monsoon["RAINFALL"].where(stable_mask)

# Create output dataset
output_ds = monsoon_rain.to_dataset(name="RAINFALL")

output_ds.attrs["description"] = (
    "IMD daily gridded rainfall observations "
    "for June to September, 2020-2024"
)

output_file = output_folder / "india_monsoon_rainfall_2020_2024.nc"

print("Saving monsoon dataset...")

output_ds.to_netcdf(output_file)

# Display verification information
print("\n========== MONSOON DATASET SUMMARY ==========")

print("Years: 2020-2024")
print("Months: June, July, August, September")
print("Total monsoon days:", output_ds.sizes["TIME"])
print("Latitude points:", output_ds.sizes["LATITUDE"])
print("Longitude points:", output_ds.sizes["LONGITUDE"])
print("Consistently valid grid cells:", int(stable_mask.sum().values))
print(
    "Missing values:",
    int(output_ds["RAINFALL"].isnull().sum().values)
)
print(
    "Maximum rainfall:",
    float(output_ds["RAINFALL"].max(skipna=True).values),
    "mm"
)

print("Output file:", output_file)
print("\nMONSOON DATASET CREATED SUCCESSFULLY!")

output_ds.close()
ds.close()
