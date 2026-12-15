
import xarray as xr
import numpy as np
from pathlib import Path

file_path = Path("dataset/processed/india_rainfall_2020_2024.nc")

ds = xr.open_dataset(file_path)
rain = ds["RAINFALL"]

print("\n========== DATA QUALITY ANALYSIS ==========")

# 1. Missing-value percentage
total = rain.size
missing = int(rain.isnull().sum().values)
valid = total - missing

print("\n1. OVERALL DATA")
print("Total values:", total)
print("Valid values:", valid)
print("Missing values:", missing)
print("Missing percentage:", round(missing / total * 100, 2), "%")

# 2. Grid cells with at least one valid observation
valid_grid_cells = rain.notnull().any(dim="TIME")
print("\n2. SPATIAL COVERAGE")
print("Total grid cells:", rain.sizes["LATITUDE"] * rain.sizes["LONGITUDE"])
print("Grid cells with rainfall data:", int(valid_grid_cells.sum().values))

# 3. Daily coverage
daily_valid = rain.notnull().sum(dim=["LATITUDE", "LONGITUDE"])

print("\n3. DAILY COVERAGE")
print("Minimum valid cells in a day:", int(daily_valid.min().values))
print("Median valid cells per day:", float(daily_valid.median().values))
print("Maximum valid cells in a day:", int(daily_valid.max().values))

# 4. Rainfall distribution
print("\n4. RAINFALL DISTRIBUTION")
for percentile in [50, 75, 90, 95, 99, 99.9]:
    value = float(rain.quantile(percentile / 100, skipna=True).values)
    print(f"{percentile}th percentile:", round(value, 2), "mm")

# 5. Check unusual values
print("\n5. VALUE VALIDATION")
print("Negative rainfall values:", int((rain < 0).sum().values))
print("Values above 500 mm:", int((rain > 500).sum().values))
print("Values above 900 mm:", int((rain > 900).sum().values))

# 6. Metadata
print("\n6. RAINFALL METADATA")
print("Attributes:", rain.attrs)
print("Encoding:", rain.encoding)

ds.close()
print("\nDATA QUALITY ANALYSIS COMPLETED!")
