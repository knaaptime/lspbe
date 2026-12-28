"""Build the two Los Angeles files that the spatial models chapter reads.

data/la_tracts.geojson: 2020 tract boundaries, simplified by 25 meters as one
coverage, so that neighbors keep their shared edges.
data/la_rental_units.csv: rental units and location, for the same tracts, from
the 2017-2021 American Community Survey and the Census Bureau's coastline.

The book's environment does not run this script. It needs geosnap, geopandas,
and shapely >= 2.1, and downloads about 1 GB from www2.census.gov.
"""

from pathlib import Path

import geopandas as gpd
import pandas as pd
from bayesplain.datasets import load_tracts
from geosnap import DataStore
from shapely import Point

DATA = Path(__file__).parents[1] / "data"
CENSUS = "https://www2.census.gov"
TABLES = f"{CENSUS}/programs-surveys/acs/summary_file/2021/table-based-SF/data/5YRData"
COAST = f"{CENSUS}/geo/tiger/TIGER2021/COASTLINE/tl_2021_us_coastline.zip"
CITY_HALL = Point(-118.2427, 34.0537)


def table(name):
    """One ACS table for the tracts of Los Angeles County."""
    rows = pd.read_csv(
        f"{TABLES}/acsdt5y2021-{name}.dat", sep="|", dtype={"GEO_ID": str}
    )
    rows = rows[rows["GEO_ID"].str.startswith("1400000US06037")]
    rows.index = rows["GEO_ID"].str[-11:].astype(int).rename("geoid")
    numbers = rows.drop(columns="GEO_ID").apply(pd.to_numeric)
    return numbers.where(numbers >= 0)  # large negative codes mark missing


tracts = load_tracts()["geoid"]

shapes = DataStore().tracts_2020(states=["06"])
shapes["geoid"] = shapes["geoid"].astype(int)
shapes = shapes[shapes["geoid"].isin(tracts)][["geoid", "geometry"]]
shapes = shapes.sort_values("geoid").to_crs("EPSG:3310")
centers = shapes.set_index("geoid").centroid

simple = shapes.copy()
simple["geometry"] = simple.simplify_coverage(25)
simple.to_crs("EPSG:4326").to_file(
    DATA / "la_tracts.geojson", driver="GeoJSON", COORDINATE_PRECISION=5
)

# renter-occupied units: rooms, year built, year moved in, income, structure
renters = table("b25032")
units = pd.DataFrame(
    {
        "rooms": table("b25021")["B25021_E003"],
        # 0 codes a median of 1939 or earlier
        "year_built": table("b25037")["B25037_E003"].replace(0, 1939),
        "single_family": 100
        * (renters["B25032_E014"] + renters["B25032_E015"])
        / renters["B25032_E013"],
        "year_moved_in": table("b25039")["B25039_E003"],
        "renter_income_k": table("b25119")["B25119_E003"] / 1000,
    }
).loc[centers.index]

coast = gpd.read_file(COAST).cx[-121:-116, 32:36].to_crs("EPSG:3310")
hall = gpd.GeoSeries([CITY_HALL], crs="EPSG:4326").to_crs("EPSG:3310")[0]
units["coast_km"] = centers.distance(coast.union_all()) / 1000
units["city_hall_km"] = centers.distance(hall) / 1000

units.round(2).to_csv(DATA / "la_rental_units.csv")
