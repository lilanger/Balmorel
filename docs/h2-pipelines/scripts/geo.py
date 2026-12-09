import geopandas as gpd, pandas as pd, glob, os, math
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
import os
GEO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','base','auxils','plotting_tool','input','geo_files')
co=pd.read_csv(GEO+"/coordinates_RRR.csv").set_index('RRR')
REGIONS={}
for f in glob.glob(GEO+"/geojson_files/*.geojson"):
    g=gpd.read_file(f); REGIONS[os.path.basename(f)[:-8]]=g.to_crs(3035).geometry.union_all()
LAND=unary_union(list(REGIONS.values()))
def pt(r): return gpd.GeoSeries([Point(co.loc[r,'Lon'],co.loc[r,'Lat'])],crs=4326).to_crs(3035)[0]
def gc(a,b):
    la1,lo1,la2,lo2=map(math.radians,[co.loc[a,'Lat'],co.loc[a,'Lon'],co.loc[b,'Lat'],co.loc[b,'Lon']])
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*6371.0088*math.asin(math.sqrt(h))
def split(a,b):
    """great-circle km and onshore share of the straight line between centres"""
    L=LineString([pt(a),pt(b)]); on=L.intersection(LAND).length/L.length if L.length else 0
    return gc(a,b), on

ALIAS={'FI':'FIN'}   # FI.geojson is an exact copy of FIN.geojson
def crossed(a,b,min_km=5):
    """model regions other than a and b whose land the straight line crosses for more than min_km"""
    L=LineString([pt(a),pt(b)])
    return {ALIAS.get(r,r) for r,g in REGIONS.items() if L.intersection(g).length/1000>min_km} - {a,b}
def near(a,b,km=100):
    """model regions other than a and b whose land lies within km of the straight line"""
    L=LineString([pt(a),pt(b)]).buffer(km*1000)
    return {ALIAS.get(r,r) for r,g in REGIONS.items() if L.intersects(g)} - {a,b}
