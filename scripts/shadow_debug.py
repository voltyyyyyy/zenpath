import matplotlib.pyplot as plt
from shapely.geometry import Polygon
from shapely.affinity import translate

# 1. Create a simple Square Building (10m x 10m)
# Coordinates: (0,0) to (10,10)
building = Polygon([(0, 0), (10, 0), (10, 10), (0, 10)])

# 2. Define a Shadow Vector
# Let's say the sun pushes the shadow 20 meters to the Right (East) and 10 meters Up (North)
dx = 20
dy = 10

# 3. The Math Step-by-Step

# Step A: Slide the Roof (The "Ghost" Building)
shifted_roof = translate(building, xoff=dx, yoff=dy)

# Step B: The Convex Hull (The Rubber Band)
# Union combines them into one group, convex_hull wraps them
shadow_shape = building.union(shifted_roof).convex_hull

# 4. Visualization
fig, ax = plt.subplots(figsize=(8, 8))

# Plot the Final Shadow (Gray Area)
x, y = shadow_shape.exterior.xy
ax.fill(x, y, color='gray', alpha=0.5, label='Final Shadow (Convex Hull)')

# Plot the "Shifted Roof" (Dashed Red Line) - Where the shadow ends
x, y = shifted_roof.exterior.xy
ax.plot(x, y, color='red', linestyle='--', linewidth=2, label='Shifted Roof')

# Plot the Original Building (Blue) - Where the building stands
x, y = building.exterior.xy
ax.fill(x, y, color='blue', alpha=0.7, label='Building Base')

# Setup graph
ax.set_title("How the Shadow is Created")
ax.legend()
ax.grid(True)
ax.set_aspect('equal')

# Save and Show
plt.savefig("debug_shadow_step_by_step.png")
print("Saved visualization to 'debug_shadow_step_by_step.png'")