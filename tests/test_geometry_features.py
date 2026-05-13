import geopandas as gpd
from shapely.geometry import Polygon
from src.gdynia_db.geometry_features import add_geometry_features

def test_geometry_features():
    gdf=gpd.GeoDataFrame(geometry=[Polygon([(0,0),(10,0),(10,10),(0,10)])], crs="EPSG:2180")
    out=add_geometry_features(gdf)
    assert out.loc[0,"area_m2"]==100
