
import xarray as xr
import numpy as np
from pathlib import Path

file_path = Path("dataset/processed/india_rainfall_2020_2024.nc")

ds = xr.open_dataset(file_path)
rain = ds["RAINFALL"]

values = rain.values
valid = np.isfinite(values)

print("\n========== SPATIAL COVERAGE ==========")

# Count valid observations for each grid cell
valid_counts = valid.sum(axis=0)

always_valid = int((valid_counts == len(ds["TIME"])).sum())
sometimes_valid = int(
    ((valid_counts > 0) & (valid_counts < len(ds["TIME"]))).sum()
)
never_valid = int((valid_counts == 0).sum())

print("Always valid grid cells:", always_valid)
print("Sometimes missing grid cells:", sometimes_valid)
print("Never valid grid cells:", never_valid)

print("\n========== DAYS WITH REDUCED COVERAGE ==========")

daily_counts = valid.sum(axis=(1, 2))
unusual_days = np.where(daily_counts < daily_counts.max())[0]

print("Number of days with reduced coverage:", len(unusual_days))

for index in unusual_days[:20]:
    print(
        str(ds["TIME"].values[index]),
        "- Valid cells:",
        int(daily_counts[index])
    )

print("\n========== EXTREME RAINFALL LOCATIONS ==========")

extreme_indices = np.argwhere(
    np.isfinite(values) & (values > 500)
)

extreme_records = []

for t, lat, lon in extreme_indices:
    extreme_records.append((
        float(values[t, lat, lon]),
        str(ds["TIME"].values[t])[:10],
        float(ds["LATITUDE"].values[lat]),
        float(ds["LONGITUDE"].values[lon])
    ))

extreme_records.sort(reverse=True)

for rainfall, date, latitude, longitude in extreme_records[:15]:
    print(
        f"Rainfall: {rainfall:.2f} mm | "
        f"Date: {date} | "
        f"Latitude: {latitude} | "
        f"Longitude: {longitude}"
    )

ds.close()

print("\nINSPECTION COMPLETED!")
