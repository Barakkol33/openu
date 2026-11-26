"""Loaders for every dataset used in the notebooks.

Each function downloads the data from its original public source the first time
it is called, caches it under ``data/`` next to this file, and returns a pandas
DataFrame. Nothing here is redistributed: the files are fetched from the
publishers, and ``data/`` is git-ignored.
"""

from pathlib import Path
from urllib.request import urlopen

import pandas as pd

DATA = Path(__file__).resolve().parent / "data"

SOURCES = {
    # US National Center for Health Statistics, via data.cdc.gov
    "death_rates.csv": "https://data.cdc.gov/api/views/w9j2-ggv5/rows.csv?accessType=DOWNLOAD",
    # CDC Interactive Atlas of Heart Disease and Stroke, via data.cdc.gov
    "heart_mortality.csv": (
        "https://data.cdc.gov/resource/48mw-5apu.csv"
        "?$select=locationabbr,locationdesc,data_value&$limit=100000"
    ),
    # NYC Department of Health air-quality surveillance, via NYC Open Data
    "nyc_air_quality.csv": "https://data.cityofnewyork.us/api/views/c3uy-2p5r/rows.csv?accessType=DOWNLOAD",
    # NYC Department of City Planning, population by Neighborhood Tabulation Area
    "nyc_population.csv": "https://data.cityofnewyork.us/resource/swpk-hqdp.csv?$limit=1000",
    # NYC DOT posted speed limits, one row per street segment
    "nyc_speed_limits.csv": (
        "https://data.cityofnewyork.us/resource/5mad-ntua.csv"
        "?$select=street,postvz_sl,shape_leng&$limit=500000"
    ),
    # UCI Machine Learning Repository
    "iris.data": "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data",
    "wdbc.data": (
        "https://archive.ics.uci.edu/ml/machine-learning-databases/"
        "breast-cancer-wisconsin/wdbc.data"
    ),
}


def _fetch(name):
    """Return the local path of a source file, downloading it on first use."""
    path = DATA / name
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        with urlopen(SOURCES[name], timeout=300) as response:
            path.write_bytes(response.read())
    return path


def load_iris():
    """Fisher's iris: 150 flowers, 4 measurements in cm, and the species."""
    cols = ["sepal length", "sepal width", "petal length", "petal width", "class"]
    return pd.read_csv(_fetch("iris.data"), header=None, names=cols).dropna()


def load_wdbc():
    """Wisconsin Diagnostic Breast Cancer: 569 biopsies, 30 features, diagnosis M/B."""
    base = ["radius", "texture", "perimeter", "area", "smoothness", "compactness",
            "concavity", "concave points", "symmetry", "fractal_dimension"]
    features = [f"{b}_{stat}" for stat in ("mean", "se", "worst") for b in base]
    return pd.read_csv(_fetch("wdbc.data"), header=None, names=["id", "diagnosis"] + features)


def load_death_rates():
    """US age-adjusted death rate and life expectancy at birth, from 1900, by race and sex."""
    return pd.read_csv(_fetch("death_rates.csv"))


def load_heart_mortality():
    """US heart-disease mortality (adults 35+) per 100,000, by state/territory and county."""
    df = pd.read_csv(_fetch("heart_mortality.csv"))
    return df.rename(columns={"locationabbr": "LocationAbbr", "locationdesc": "LocationDesc",
                              "data_value": "MortalityPer100k"})


def load_nyc_air_quality():
    """NYC air-quality indicators per neighbourhood, borough and city, over time."""
    return pd.read_csv(_fetch("nyc_air_quality.csv"))


def load_nyc_population():
    """NYC population per Neighborhood Tabulation Area, for 2000 and 2010."""
    df = pd.read_csv(_fetch("nyc_population.csv"))
    return df.rename(columns={"borough": "Borough", "year": "Year", "nta_name": "NTA Name",
                              "population": "Population"})


def load_nyc_speed_limits():
    """NYC posted speed limit per street segment; a limit of 0 means 'not recorded'."""
    df = pd.read_csv(_fetch("nyc_speed_limits.csv"))
    return df.rename(columns={"street": "Street", "postvz_sl": "SpeedLimit",
                              "shape_leng": "LengthFt"})


def load_house_prices():
    """Ames, Iowa house sales (De Cock, 2011) from OpenML: size, bedrooms and price."""
    from sklearn.datasets import fetch_openml
    ames = fetch_openml(name="house_prices", as_frame=True, data_home=str(DATA / "openml"))
    df = ames.frame
    return pd.DataFrame({"size": df["GrLivArea"], "rooms": df["BedroomAbvGr"],
                         "price": df["SalePrice"]})
