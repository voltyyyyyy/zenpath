import osmnx as ox
import geopandas as gpd
import pandas as pd

GRAPH_FILE = "data/raw/singapore_bugis.graphml"
SHADOW_FILE = "data/raw/shadows_0900.parquet"
OUTPUT_FILE = "data/processed/bugis_shaded_0900.graphml"

def merge_shadows_precise():
    print("--- PRECISE SHADOW MAPPING STARTING ---")
    
    # 1. Load Data
    print("Loading Graph and Shadows...")
    G = ox.load_graphml(GRAPH_FILE)
    nodes_gdf, edges_gdf = ox.graph_to_gdfs(G)
    
    shadows = gpd.read_parquet(SHADOW_FILE)
    
    # Safety: Align CRS
    if edges_gdf.crs != shadows.crs:
        shadows = shadows.to_crs(edges_gdf.crs)

    # 2. PREPARE DATA (THE FIX IS HERE)
    # We must reset the index so 'u', 'v', 'key' become normal columns.
    # Otherwise, gpd.overlay() deletes them.
    edges_gdf = edges_gdf.reset_index()
    
    # Calculate total length (baseline)
    edges_gdf['total_length'] = edges_gdf.length

    # 3. The Cookie Cutter (Intersection)
    print("Calculating exact shadow overlaps (Geometric Overlay)...")
    
    # This creates the "Road Shards"
    # Note: keep_geom_type=False allows point/line intersections, 
    # preventing the 'UserWarning' you saw earlier.
    intersection = gpd.overlay(edges_gdf, shadows, how='intersection', keep_geom_type=False)
    
    # Calculate length of the shaded shards
    intersection['shadow_len'] = intersection.length
    
    # 4. Aggregate Math
    # Now this works because 'u', 'v', 'key' are real columns in 'intersection'
    shadow_stats = intersection.groupby(['u', 'v', 'key'])['shadow_len'].sum()
    
    print(f"Found {len(shadow_stats)} road segments with partial/full shade.")

    # 5. Update the Graph
    count = 0
    for u, v, k, data in G.edges(keys=True, data=True):
        # Default: 0.0 (Sunny)
        data['shadow_ratio'] = 0.0
        
        # Check if we have shadow data for this specific edge
        if (u, v, k) in shadow_stats.index:
            total_len = float(data.get('length', 1.0))
            shade_len = shadow_stats.loc[(u, v, k)]
            
            # Calculate Ratio (Cap at 1.0 just in case)
            if total_len > 0:
                ratio = min(shade_len / total_len, 1.0)
                data['shadow_ratio'] = ratio
                count += 1
            
    print(f"Updated {count} edges with shadow ratios.")
    
    # 6. Save
    ox.save_graphml(G, OUTPUT_FILE)
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    merge_shadows_precise()