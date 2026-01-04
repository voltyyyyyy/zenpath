import osmnx as ox
import matplotlib.pyplot as plt

# Force matplotlib to use a non-interactive backend that works everywhere
import matplotlib
matplotlib.use('Agg') 

print("Loading map from file...")
G = ox.load_graphml("data/raw/singapore_bugis.graphml")
print(f"Loaded! The map has {len(G.edges)} streets.")

print("Generating image...")
fig, ax = ox.plot_graph(G, 
                        node_size=0, 
                        edge_color="cyan", 
                        edge_linewidth=0.7,
                        bgcolor="black",
                        show=False) # Important: Don't try to show it yet

# Save it to a file instead of a popup
output_file = "my_cool_map.png"
fig.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='black')

print(f"Done! Open '{output_file}' in your folder to see it.")