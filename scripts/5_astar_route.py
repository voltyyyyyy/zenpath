import osmnx as ox
import networkx as nx
import math
import matplotlib.pyplot as plt

GRAPH_FILE = "data/processed/bugis_shaded_0900.graphml"

# --- Heuristics ---
def dist_heuristic(u, v):
    x1, y1 = G.nodes[u]['x'], G.nodes[u]['y']
    x2, y2 = G.nodes[v]['x'], G.nodes[v]['y']
    return math.hypot(x2 - x1, y2 - y1)

def cool_heuristic(u, v):
    # In the best case (100% shade), the cost is 0.5 * length.
    return dist_heuristic(u, v) * 0.5

def find_routes_precise():
    print("--- PRECISE A* ROUTING ---")
    global G
    G = ox.load_graphml(GRAPH_FILE)
    
    # Points
    sorted_nodes = sorted(list(G.nodes(data=True)), key=lambda x: x[1]['x'])
    start = sorted_nodes[0][0]
    end = sorted_nodes[-1][0]

    # 1. Route Fast (Physical Length)
    # Ensure lengths are floats
    for u, v, data in G.edges(data=True):
        data['length'] = float(data.get('length', 1.0))
        
    route_fast = nx.astar_path(G, start, end, heuristic=dist_heuristic, weight='length')

    # 2. Route Cool (Weighted Cost)
    # Formula: Cost = (Sunny_Len * 1.0) + (Shady_Len * 0.5)
    # Simplified: Cost = Length * (1 - 0.5 * Ratio)
    for u, v, data in G.edges(data=True):
        length = data['length']
        ratio = float(data.get('shadow_ratio', 0.0))
        
        # If Ratio is 1.0 (Full Shade) -> Cost is 0.5 * Len
        # If Ratio is 0.0 (Full Sun)   -> Cost is 1.0 * Len
        # If Ratio is 0.5 (Half Shade) -> Cost is 0.75 * Len
        data['weighted_len'] = length * (1.0 - (0.5 * ratio))

    route_cool = nx.astar_path(G, start, end, heuristic=cool_heuristic, weight='weighted_len')
    
    # Stats
    len_fast = nx.path_weight(G, route_fast, weight='length')
    len_cool = nx.path_weight(G, route_cool, weight='length')
    
    print(f"Fast Route: {len_fast:.0f}m")
    print(f"Cool Route: {len_cool:.0f}m")

    # 3. Plot
    print("Generating Image...")
    fig, ax = ox.plot_graph(G, node_size=0, edge_color="#9B9797", edge_alpha=0.5,
                            bgcolor='black', figsize=(12,12), show=False, close=False)
    
    ox.plot_graph_route(G, route_fast, ax=ax, route_color='red', route_linewidth=5, route_alpha=0.7, show=False, close=False)
    ox.plot_graph_route(G, route_cool, ax=ax, route_color='cyan', route_linewidth=3, route_alpha=1.0, show=False, close=False)
    
    fig.savefig("astar_precise.png", dpi=300, facecolor='black')
    plt.close(fig)
    print("Done. Open 'astar_precise.png'.")

if __name__ == "__main__":
    find_routes_precise()