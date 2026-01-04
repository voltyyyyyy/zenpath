import osmnx as ox
import pandas as pd
import geopandas as gpd

# 1. Config: Center of Bugis (Lat, Lon)
CENTER_POINT = (1.3000, 103.8560) 
RADIUS_METERS = 500  # 500m radius circle (1km wide area)

# Default height for missing data (approx 6 stories)
DEFAULT_HEIGHT = 20.0 

def fetch_clean_buildings():
    print(f"--- FETCHING DATA (Radius: {RADIUS_METERS}m) ---")
    
    # 2. Download by Point + Distance (The "Big Net" approach)
    tags = {'building': True}
    gdf = ox.features_from_point(CENTER_POINT, tags, dist=RADIUS_METERS)
    
    # Filter: Keep only Polygons (ignore points/lines)
    gdf = gdf[gdf.geometry.type == 'Polygon'].copy()
    
    print(f"Buildings Found: {len(gdf)}")
    
    # 3. Clean the Height Column
    # Create a new column 'height_m' that is clean numbers
    if 'height' not in gdf.columns:
        gdf['height'] = float('nan')
        
    # Convert 'height' to numeric (turns 'approx 12' into NaN)
    gdf['height_clean'] = pd.to_numeric(gdf['height'], errors='coerce')
    
    # 4. The Fix: Fill NaNs with Default
    missing_count = gdf['height_clean'].isna().sum()
    print(f"Buildings with valid height: {len(gdf) - missing_count}")
    print(f"Buildings missing height: {missing_count} (We will set these to {DEFAULT_HEIGHT}m)")
    
    # Impute the missing values
    gdf['height_clean'] = gdf['height_clean'].fillna(DEFAULT_HEIGHT)
    
    # 5. Save the "Production Ready" file
    # We only keep the geometry and the clean height
    final_gdf = gdf[['geometry', 'height_clean']]
    final_gdf.to_parquet("data/raw/buildings_clean.parquet")
    print("\nSuccess! Saved cleaned data to 'data/raw/buildings_clean.parquet'")

if __name__ == "__main__":
    fetch_clean_buildings()