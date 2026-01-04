import osmnx as ox
import networkx as nx
import matplotlib.pyplot as plt

# We skip the 'processed' file and go straight to the raw download
# to see if the foundation is solid.
GRAPH_FILE = "data/raw/singapore_bugis.graphml"

def diagnose():
    print("--- DIAGNOSTIC MODE ---")
    
    # 1. Load Data
    try:
        G = ox.load_graphml(GRAPH_FILE)
    except Exception as e:
        print(f"ERROR: Could not load file. {e}")
        return

    # 2. Check Data Volume
    print(f"Edges: {len(G.edges)}")
    print(f"Nodes: {len(G.nodes)}")
    
    if len(G.edges) < 10:
        print("FAIL: The map is basically empty. Re-run Script 1!")
        return

    # 3. Check Coordinate Bounds (The Camera Check)
    # We look at the X and Y numbers. 
    # If they are small (1.3, 103.8), it is Lat/Lon.
    # If they are huge (300000, 150000), it is Meters.
    xs = [data['x'] for n, data in G.nodes(data=True)]
    ys = [data['y'] for n, data in G.nodes(data=True)]
    
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    
    print(f"X Range: {min_x:.2f} to {max_x:.2f}")
    print(f"Y Range: {min_y:.2f} to {max_y:.2f}")

    # 4. Force Plot (Manual Mode)
    # We don't use ox.plot_graph. We draw lines manually.
    print("Force drawing raw lines...")
    fig, ax = plt.subplots(figsize=(10,10), facecolor='white')
    
    # Plot every street as a simple black line
    for u, v, data in G.edges(data=True):
        # Get coordinates of the two ends of the road
        x1 = G.nodes[u]['x']
        y1 = G.nodes[u]['y']
        x2 = G.nodes[v]['x']
        y2 = G.nodes[v]['y']
        
        # Plot line
        ax.plot([x1, x2], [y1, y2], color='black', linewidth=1, alpha=0.5)

    # Force the camera to look EXACTLY at the data
    ax.set_xlim(min_x, max_x)
    ax.set_ylim(min_y, max_y)
    
    plt.savefig("debug_force_visible.png")
    print("Saved 'debug_force_visible.png'. Check it now.")

if __name__ == "__main__":
    diagnose()