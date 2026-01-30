import os

steps = [
    "Extract/01_Extract_From_Files.ipynb",
    "Extract/02_Extract_From_API.ipynb",
    "Extract/03_Extract_From_DB.ipynb",
    "Transform/04_transform_staging.ipynb",
    "Load/05_loading_DWH.ipynb"
]

for step in steps:
    print(f"Running: {step}")
    os.system(f"python -m jupyter nbconvert --to notebook --execute {step}")
