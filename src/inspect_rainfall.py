import xarray as xr
from pathlib import Path

# Location of rainfall datasets
data_folder = Path("dataset/raw")

# Find all NetCDF files
files = sorted(data_folder.glob("*.nc"))

print("TOTAL DATASETS FOUND:", len(files))

if len(files) == 0:
    print("No NetCDF files found!")
else:
    for file in files:

        print("\n" + "=" * 60)
        print("FILE:", file.name)
        print("=" * 60)

        try:
            with xr.open_dataset(file) as ds:

                print("\nDimensions:")
                print(ds.sizes)

                print("\nData variables:")
                for name in ds.data_vars:
                    print(name, ds[name].dims, ds[name].attrs)

                print("\nCoordinates:")
                for name in ds.coords:
                    print(name, ds[name].dims)

                print("\nDataset attributes:")
                print(ds.attrs)

                print("\nDataset successfully inspected!")

        except Exception as error:
            print("Error reading file:", error)
