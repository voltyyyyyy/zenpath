# ZenPath 🌳☀️

A smart route finder that analyzes building shadows to find the coolest (literally!) walking paths in urban environments.

## Overview

ZenPath uses geospatial analysis to:

- Fetch street maps and building data from OpenStreetMap
- Calculate building shadows based on sun position
- Map shadows to street networks
- Find optimal routes that maximize time in shade

## Project Structure

```
zenpath/
├── scripts/
│   ├── 1_fetch_map.py          # Fetch map data from OSM
│   ├── 2_check_buildings.py    # Verify building data
│   ├── 3_generate_shadows.py   # Calculate building shadows
│   ├── 4_map_shadows_to_streets.py  # Map shadows to street network
│   ├── 5_astar_route.py        # A* pathfinding with shadow awareness
│   ├── 5_find_cool_route.py    # Alternative route finding
│   └── 6_final_demo.py         # Complete demonstration
├── data/
│   ├── raw/                    # Raw data files
│   └── processed/              # Processed data files
└── cache/                      # Cached API responses
```

## Getting Started

### Prerequisites

- Python 3.8+
- Required packages (install via pip):
  ```bash
  pip install osmnx networkx numpy pandas geopandas shapely matplotlib
  ```

### Usage

Run the demo to see ZenPath in action:

```bash
python scripts/6_final_demo.py
```

Or run scripts individually for step-by-step processing:

```bash
python scripts/1_fetch_map.py
python scripts/2_check_buildings.py
python scripts/3_generate_shadows.py
python scripts/4_map_shadows_to_streets.py
python scripts/5_astar_route.py
```

## Features

- **Shadow Analysis**: Calculates building shadows based on sun elevation and azimuth
- **Route Optimization**: Uses A\* algorithm to find shade-maximizing paths
- **Visualization**: Generates maps showing shadows and optimal routes
- **Real-world Data**: Works with actual city data from OpenStreetMap

## Example Output

The project generates visualizations showing:

- Building footprints (gray)
- Shadow patterns (blue)
- Recommended cool route (green)
- Comparison with shortest route (red)

## Demo Location

The current implementation uses the Bugis area in Singapore as a demonstration location.

## License

This project is open source and available for educational and research purposes.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
