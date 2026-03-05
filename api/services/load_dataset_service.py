"""Importing pandas libarary for data analytics

"""
import pathlib
import pandas as pd

def load(csv_path=None):
    """Loads data from specified route
    """
    if csv_path is None:
        # Get the absolute path relative to this script
        script_dir = pathlib.Path(__file__).parent.parent.parent
        csv_path = script_dir / "data" / "data.csv"

    loaded = pd.read_csv(csv_path)

    return loaded
