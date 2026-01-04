import osmnx as ox
import matplotlib.pyplot as plt

FILE_PATH = "data/raw/singapore_bugis.graphml"

def inspect_map():
    print(f"--- INSPECTING: {FILE_PATH} ---")
    
    # 1. Load the file
    try:
        G = ox.load_graphml(FILE_PATH)
    except FileNotFoundError:
        print("ERROR: File not found! Did you run Script 1?")
        return

    # 2. Check the Stats (The textual truth)
    # If these numbers are 0, the download failed.
    num_nodes = len(G.nodes)
    num_edges = len(G.edges)
    print(f"Nodes: {num_nodes}")
    print(f"Edges: {num_edges}")
    
    if num_edges == 0:
        print("CRITICAL ERROR: The map is empty.")
        return

    # 3. Check the Coordinate System
    # We want to see if it's "epsg:4326" (Lat/Lon) or "epsg:32648" (Meters)
    crs = G.graph.get('crs', 'Unknown')
    print(f"Coordinate System: {crs}")

    # 4. Force a visible plot
    print("Generating high-contrast debug image...")
    
    # We use a simple white background with thick red lines to ensure visibility
    fig, ax = ox.plot_graph(G, 
                            node_size=5,       # Draw dots for intersections
                            node_color='blue', 
                            edge_color='red',  # Bright red roads
                            edge_linewidth=2,  # Thick lines
                            bgcolor='white',   # White background
                            show=False)
    
    output_file = "debug_map_view.png"
    fig.savefig(output_file)
    print(f"Saved to {output_file}. Open it now.")

if __name__ == "__main__":
    inspect_map()