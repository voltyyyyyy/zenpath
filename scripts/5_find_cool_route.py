import osmnx as ox
import networkx as nx
import matplotlib.pyplot as plt

GRAPH_FILE = "data/processed/bugis_shaded_0900.graphml"

def find_routes():
    print("--- HIGH CONTRAST ROUTING ---")
    G = ox.load_graphml(GRAPH_FILE)
    
    # 1. Pick Points (West to East)
    sorted_nodes = sorted(list(G.nodes(data=True)), key=lambda x: x[1]['x'])
    start_node = sorted_nodes[0][0]
    end_node = sorted_nodes[-1][0]

    # 2. Calculate Routes
    # Route A (Fast)
    for u, v, data in G.edges(data=True):
        data['length'] = float(data.get('length', 1)) # Clean data
    route_fast = nx.shortest_path(G, start_node, end_node, weight='length')

    # Route B (Cool)
    for u, v, data in G.edges(data=True):
        shade = float(data.get('shade_cost', 1.0))
        data['weighted_len'] = data['length'] * shade
    route_cool = nx.shortest_path(G, start_node, end_node, weight='weighted_len')

    # 3. FORCE VISIBLE PLOT
    print("Generating High-Contrast Plot...")
    
    # Let OSMnx create the figure - this is the key fix
    fig, ax = ox.plot_graph(G, node_size=0, edge_color='white', edge_alpha=0.3, 
                            bgcolor='black', figsize=(12, 12), show=False, close=False)
    
    # Draw Fast Route (Red, Thick)
    ox.plot_graph_route(G, route_fast, ax=ax, route_color='red', route_linewidth=5, 
                        route_alpha=0.8, show=False, close=False)
    
    # Draw Cool Route (Cyan, Thick)
    ox.plot_graph_route(G, route_cool, ax=ax, route_color='cyan', route_linewidth=4, 
                        route_alpha=0.9, show=False, close=False)
    
    fig.savefig("route_comparison.png", dpi=300, facecolor='black')
    plt.close(fig)
    print("Saved 'route_comparison.png'. check it now.")

if __name__ == "__main__":
    find_routes()
