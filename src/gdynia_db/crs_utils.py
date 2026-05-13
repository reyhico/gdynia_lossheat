"""crs_utils."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import geopandas as gpd

def print_crs_report(gdf: gpd.GeoDataFrame, name: str) -> None:
    print(f"[{name}] crs={gdf.crs}, bounds={gdf.total_bounds}")

def fix_budynki_crs(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    print_crs_report(gdf, "budynki_original")
    gdf = gdf.set_crs("EPSG:3857", allow_override=True)
    return gdf.to_crs("EPSG:2180")
