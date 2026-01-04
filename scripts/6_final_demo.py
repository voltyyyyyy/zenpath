import osmnx as ox
import networkx as nx
import geopandas as gpd
import matplotlib.pyplot as plt

# Files (We skip the 'processed' intermediate file)
MAP_FILE = "data/raw/singapore_bugis.graphml"
SHADOW_FILE = "data/raw/shadows_0900.parquet"

def run_full_simulation():
    print("--- ZENPATH FINAL SIMULATION ---")
    
    # 1. Load the Clean Map
    print("1. Loading Map...")
    G = ox.load_graphml(MAP_FILE)
    nodes_gdf, edges_gdf = ox.graph_to_gdfs(G)
    
    # 2. Load the Shadows
    print("2. Loading Shadows...")
    shadows = gpd.read_parquet(SHADOW_FILE)
    
    # Align Coordinates (Crucial Safety Step)
    if edges_gdf.crs != shadows.crs:
        print(f"   Re-projecting shadows to match map...")
        shadows = shadows.to_crs(edges_gdf.crs)

    # 3. The Merge (In-Memory)
    print("3. Mapping Shadows to Streets...")
    # Find intersections
    shaded_roads = gpd.sjoin(edges_gdf, shadows, how="inner", predicate="intersects")
    shaded_indices = set(shaded_roads.index)
    
    # Tag the graph directly
    for u, v, k, data in G.edges(keys=True, data=True):
        data['length'] = float(data.get('length', 1.0)) # Ensure float
        
        if (u, v, k) in shaded_indices:
            data['shade_cost'] = 0.5  # Cool
        else:
            data['shade_cost'] = 1.0  # Hot
            
        # Calculate Weighted Length immediately
        data['weighted_len'] = data['length'] * data['shade_cost']

    # 4. Routing
    print("4. Calculating Paths...")
    # Pick West-most and East-most nodes
    sorted_nodes = sorted(list(G.nodes(data=True)), key=lambda x: x[1]['x'])
    start_node = sorted_nodes[0][0]
    end_node = sorted_nodes[-1][0]
    
    # Path A: Fast (Red)
    route_fast = nx.shortest_path(G, start_node, end_node, weight='length')
    len_fast = nx.path_weight(G, route_fast, weight='length')
    
    # Path B: Cool (Cyan)
    route_cool = nx.shortest_path(G, start_node, end_node, weight='weighted_len')
    len_cool = nx.path_weight(G, route_cool, weight='length')
    
    print(f"   Fast Route: {len_fast:.0f}m")
    print(f"   Cool Route: {len_cool:.0f}m")
    print(f"   Detour: +{len_cool - len_fast:.0f}m to stay in shade.")

    # 5. Visualization (High Contrast)
    print("5. Generating Final Image...")
    
    # Let OSMnx create the figure - this is the key fix
    fig, ax = ox.plot_graph(G, node_size=0, edge_color='white', edge_linewidth=0.5,
                            bgcolor='black', figsize=(12, 12), show=False, close=False)
    
    # A. Draw Shadows (Dim Gray) - add to existing ax
    shadows.plot(ax=ax, facecolor='#333333', edgecolor='none', alpha=0.5, zorder=0)
    
    # C. Draw Fast Route (Red)
    ox.plot_graph_route(G, route_fast, ax=ax, route_color='#ff0055', route_linewidth=4, 
                        route_alpha=0.8, show=False, close=False)
    
    # D. Draw Cool Route (Cyan) - Plotted LAST so it sits on top
    ox.plot_graph_route(G, route_cool, ax=ax, route_color='#00ffff', route_linewidth=3, 
                        route_alpha=1.0, show=False, close=False)
    
    # Zoom to the route area (Optional, but looks nice)
    ax.set_title(f"ZenPath: +{len_cool - len_fast:.0f}m Detour", color='white', fontsize=20)
    
    fig.savefig("zenpath_final_result.png", dpi=300, facecolor='black')
    plt.close(fig)
    print("SUCCESS! Open 'zenpath_final_result.png' to see your creation.")

if __name__ == "__main__":
    run_full_simulation()
