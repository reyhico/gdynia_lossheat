"""three_mx."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import geopandas as gpd

def parse_3mx_file(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))
