import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from shapely.geometry import Polygon
from shapely.affinity import translate
import math
from pysolar.solar import get_altitude, get_azimuth
from datetime import datetime
import pytz

# --- CONFIGURATION ---
TEST_TIME = datetime(2025, 6, 21, 9, 0, 0, tzinfo=pytz.timezone("Asia/Singapore"))
CENTER_LAT, CENTER_LON = 1.3000, 103.8560

def calculate_shadow_vector(height, sun_alt, sun_azi):
    # (This math function stays exactly the same)
    alt_rad = math.radians(sun_alt)
    azi_rad = math.radians(sun_azi)
    safe_alt = max(alt_rad, math.radians(5))
    length = height / math.tan(safe_alt)
    shadow_azi = azi_rad - math.pi 
    dx = length * math.sin(shadow_azi)
    dy = length * math.cos(shadow_azi)
    return dx, dy

def generate_shadows():
    print(f"--- GENERATING SHADOWS FOR {TEST_TIME.strftime('%H:%M')} ---")
    
    # 1. Load the Buildings
    buildings = gpd.read_parquet("data/raw/buildings_clean.parquet")
    print(f"Loaded {len(buildings)} buildings.")

    # --- THE FIX IS HERE ---
    # We must convert from GPS (Degrees) to Meters (UTM) so 20m = 20m
    print("Projecting buildings to meters (UTM)...")
    buildings = buildings.to_crs(buildings.estimate_utm_crs())
    # -----------------------
    
    # 2. Get Sun Position
    sun_alt = get_altitude(CENTER_LAT, CENTER_LON, TEST_TIME)
    sun_azi = get_azimuth(CENTER_LAT, CENTER_LON, TEST_TIME)
    print(f"Sun Position: Alt={sun_alt:.1f}°, Azi={sun_azi:.1f}°")
    
    if sun_alt < 0:
        print("It is night time! No shadows to generate.")
        return

    # 3. Create Shadows
    shadows = []
    print("Projecting shadows...")
    for idx, row in buildings.iterrows():
        height = row['height_clean']
        geom = row['geometry']
        
        dx, dy = calculate_shadow_vector(height, sun_alt, sun_azi)
        
        shifted_geom = translate(geom, xoff=dx, yoff=dy)
        shadow_poly = geom.union(shifted_geom).convex_hull
        shadows.append(shadow_poly)
        
    # 4. Save Results
    shadow_gdf = gpd.GeoDataFrame({'geometry': shadows}, crs=buildings.crs)
    output_file = "data/raw/shadows_0900.parquet"
    shadow_gdf.to_parquet(output_file)
    print(f"Saved {len(shadow_gdf)} shadow polygons to {output_file}")
    
    # 5. Visual Proof
    print("Generating verification image...")
    fig, ax = plt.subplots(figsize=(10, 10), facecolor='black')
    
    # Plot Shadows (Gray)
    shadow_gdf.plot(ax=ax, color='gray', alpha=0.5, zorder=1)
    # Plot Buildings (Red)
    buildings.plot(ax=ax, color='red', alpha=1.0, zorder=2)
    
    ax.set_axis_off()
    plt.savefig("shadow_verification.png", facecolor='black')
    print("Done! Check 'shadow_verification.png'.")

if __name__ == "__main__":
    generate_shadows()