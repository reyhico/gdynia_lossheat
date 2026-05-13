"""address_utils."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import geopandas as gpd

import re, unicodedata
def normalize_polish_text(text):
    if text is None: return None
    t = unicodedata.normalize("NFKD", str(text)).encode("ascii","ignore").decode().lower().strip()
    return re.sub(r"\s+", " ", t)

def split_street_house_number(address):
    if not address: return None, None
    m = re.match(r"(.+?)\s+(\S+)$", str(address).strip())
    return (m.group(1), m.group(2)) if m else (address, None)
