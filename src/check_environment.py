
import sys
import pandas as pd
import numpy as np
import xarray as xr
import sklearn
import flask

print("=" * 45)
print("MONSOON RAINFALL PROJECT")
print("=" * 45)

print("Python version:", sys.version.split()[0])
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
print("Xarray version:", xr.__version__)
print("Scikit-learn version:", sklearn.__version__)
print("Flask version:", flask.__version__) # type: ignore

print("\nEnvironment check completed successfully!")
print("Ready to begin rainfall data inspection.")
