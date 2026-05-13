import geopandas as gpd
from shapely.geometry import Polygon
from src.gdynia_db.crs_utils import fix_budynki_crs

def test_fix_budynki_crs():
    gdf=gpd.GeoDataFrame(geometry=[Polygon([(0,0),(1,0),(1,1),(0,1)])], crs="EPSG:4326")
    out=fix_budynki_crs(gdf)
    assert str(out.crs).endswith("2180")
