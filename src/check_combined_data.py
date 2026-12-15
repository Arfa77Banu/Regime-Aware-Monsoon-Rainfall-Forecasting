import xarray as xr
from pathlib import Path
import numpy as np

file_path = Path("dataset/processed/india_rainfall_2020_2024.nc")

if not file_path.exists():
    raise FileNotFoundError("Combined dataset not found!")

ds = xr.open_dataset(file_path)

print("\n--- DATASET INFORMATION ---")
print(ds)

rain = ds["RAINFALL"]

print("\n--- RAINFALL DETAILS ---")
print("Units:", rain.attrs.get("units"))
print("Data type:", rain.dtype)
print("Dimensions:", rain.dims)
print("Missing values:", int(rain.isnull().sum().values))

print("\n--- DATE RANGE ---")
print("Start date:", str(ds["TIME"].values[0]))
print("End date:", str(ds["TIME"].values[-1]))

print("\n--- COORDINATE RANGE ---")
print("Latitude:", float(ds["LATITUDE"].min()), "to", float(ds["LATITUDE"].max()))
print("Longitude:", float(ds["LONGITUDE"].min()), "to", float(ds["LONGITUDE"].max()))

print("\n--- RAINFALL VALUE CHECK ---")
print("Minimum:", float(rain.min(skipna=True)))
print("Maximum:", float(rain.max(skipna=True)))
print("Mean:", float(rain.mean(skipna=True)))

ds.close()