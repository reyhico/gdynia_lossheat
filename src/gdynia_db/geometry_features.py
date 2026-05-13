"""geometry_features."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import geopandas as gpd

def add_geometry_features(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    out = gdf.copy()
    out["area_m2"] = out.geometry.area
    out["perimeter_m"] = out.geometry.length
    out["compactness"] = (4*3.1415926535*out["area_m2"]) / (out["perimeter_m"].pow(2).replace(0, pd.NA))
    return out
