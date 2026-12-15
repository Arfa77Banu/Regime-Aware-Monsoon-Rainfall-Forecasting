
import xarray as xr
from pathlib import Path

file_path = Path(
    "dataset/processed/india_monsoon_rainfall_2020_2024.nc"
)

ds = xr.open_dataset(file_path)
rain = ds["RAINFALL"]

print("\n========== MONSOON DATA VALIDATION ==========")

# Check number of days in each year
print("\n1. MONSOON DAYS PER YEAR")

for year in range(2020, 2025):
    yearly_data = rain.sel(
        TIME=rain["TIME"].dt.year == year
    )
    print(year, ":", yearly_data.sizes["TIME"], "days")

# Check valid grid cells per day
print("\n2. VALID GRID CELLS")

daily_valid = rain.notnull().sum(
    dim=["LATITUDE", "LONGITUDE"]
)

print("Minimum:", int(daily_valid.min().values))
print("Maximum:", int(daily_valid.max().values))
print("Expected:", 4885)

# Check missing values inside the selected domain
print("\n3. MISSING VALUE CHECK")

missing_per_day = rain.isnull().sum(
    dim=["LATITUDE", "LONGITUDE"]
)

print("Minimum missing cells:", int(missing_per_day.min().values))
print("Maximum missing cells:", int(missing_per_day.max().values))

# Check date range
print("\n4. DATE RANGE")
print("Start:", str(ds["TIME"].values[0]))
print("End:", str(ds["TIME"].values[-1]))

print("\nVALIDATION COMPLETED!")

ds.close()
