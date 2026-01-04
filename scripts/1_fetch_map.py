import osmnx as ox
import matplotlib.pyplot as plt

# SAME Config as the building script
CENTER_POINT = (1.3000, 103.8560) 
RADIUS = 500

def fetch_and_save_graph():
    print(f"Downloading map for 500m radius around Bugis...")
    
    # 1. Download by Distance (Matching the buildings)
    G = ox.graph_from_point(CENTER_POINT, dist=RADIUS, network_type='walk')
    
    # 2. Project
    G_proj = ox.project_graph(G)
    
    # 3. Save
    save_path = "data/raw/singapore_bugis.graphml"
    ox.save_graphml(G_proj, filepath=save_path)
    
    print(f"Success! Graph saved with {len(G_proj.edges)} streets.")
    
    # 4. Visual Check
    fig, ax = ox.plot_graph(G_proj, node_size=0, edge_color="w", edge_linewidth=0.5, show=False)
    plt.savefig("map_preview.png")

if __name__ == "__main__":
    fetch_and_save_graph()