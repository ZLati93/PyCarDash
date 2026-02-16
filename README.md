# PyCarDash - Python Car Dashboard Simulator

A real-time automotive dashboard simulator built with Python and Tkinter. This project simulates a modern car dashboard with animated gauges displaying key vehicle metrics such as speed, RPM, fuel level, and engine temperature.
![alt text](image-1.png)
## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Project Architecture](#project-architecture)
- [Folder Structure](#folder-structure)
- [Technologies Used](#technologies-used)
- [Installation & Setup](#installation--setup)
- [How to Run the Project](#how-to-run-the-project)
- [Dashboard Components](#dashboard-components)
- [Sample Data](#sample-data)
- [Development Guidelines](#development-guidelines)
- [Future Improvements](#future-improvements)
- [License](#license)

## Project Overview

PyCarDash is a graphical desktop application that simulates an automotive dashboard with real-time animated gauges. The application displays four key vehicle metrics:

- **Speed** (km/h): Current vehicle speed
- **RPM**: Engine revolutions per minute
- **Fuel Level** (%): Remaining fuel in the tank
- **Engine Temperature** (°C): Current engine temperature

Each gauge features color-coded zones (green, orange, red) to indicate safe, warning, and danger ranges, providing a realistic dashboard experience.

## Key Features

1. **Real-time Gauge Simulation**
   - Four circular analog-style gauges with animated needles
   - Automatic updates every 1 second with simulated data

2. **Color-Coded Safety Zones**
   - Green zone: Normal/safe operating range
   - Orange zone: Warning range
   - Red zone: Danger/critical range

3. **Modern Dark Theme UI**
   - Sleek dark background (#111111)
   - High-contrast gauge colors for visibility
   - Professional automotive aesthetic

4. **Digital Value Display**
   - Central digital readout on each gauge
   - Clear labels for each metric

## Project Architecture

The project follows a simple single-file architecture with a modular design:

```
PyCarDash/
├── PyCarDash.py          # Main application entry point
├── donnees_dashboard.csv # Sample vehicle data (optional usage)
└── README.md            # Project documentation
```

### Component Flow

```
┌─────────────────────────────────────────┐
│           Tkinter Main Loop            │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│         update_dashboard()              │
│    (Called every 1000ms/1 second)      │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│    Generate/Read Simulated Data         │
│    - Speed (0-200 km/h)                 │
│    - RPM (700-8000)                     │
│    - Fuel (0-100%)                      │
│    - Temperature (60-120°C)             │
└─────────────────┬───────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────┐
│         draw_gauge()                    │
│    Renders each gauge:                  │
│    - Outer circle                       │
│    - Scale markings                     │
│    - Color zones                        │
│    - Animated needle                    │
│    - Digital value                      │
│    - Label                              │
└─────────────────────────────────────────┘
```

## Folder Structure

```
PyCarDash/
├── PyCarDash.py           # Main Python application
├── donnees_dashboard.csv  # Sample CSV data file with:
│   ├── Time (s)
│   ├── Vitesse (km/h)
│   ├── Consommation (L/100km)
│   ├── RPM
│   ├── Température (°C)
│   └── Niveau carburant (%)
└── README.md             # This documentation file
```

## Technologies Used

| Technology | Purpose | Version |
|------------|---------|---------|
| Python | Programming language | 3.x |
| Tkinter | GUI framework | Built-in |
| math | Mathematical calculations | Built-in |
| random | Data simulation | Built-in |

### Dependencies

No external dependencies are required. The project uses only Python standard library modules:

- `tkinter` - GUI components
- `random` - Random data generation
- `math` - Mathematical functions for gauge calculations

## Installation & Setup

### Prerequisites

- Python 3.x installed on your system
- No additional packages required

### Local Installation

1. **Clone or download the repository**

   
```
bash
   git clone <repository-url>
   cd PyCarDash
   
```

2. **Verify Python installation**

   
```
bash
   python --version
   
```

   Ensure you have Python 3.x installed.

## How to Run the Project

### Running the Dashboard

Simply execute the Python script:

```
bash
python PyCarDash.py
```

### Expected Output

A window will open displaying:
- Two large gauges at the top (Speed and RPM)
- Two smaller gauges at the bottom (Fuel and Temperature)
- Gauges update automatically every 1 second with new random values

### Window Controls

- **Close**: Click the window's close button to exit
- **Resize**: The window is fixed at 1000x700 pixels

## Dashboard Components

### Gauge Specifications

| Gauge | Position | Radius | Range | Unit | Colors |
|-------|----------|--------|-------|------|--------|
| Speed | Top-Left (300, 250) | 140px | 0-200 | km/h | Red needle |
| RPM | Top-Right (700, 250) | 140px | 0-8000 | RPM | Gold needle |
| Fuel | Bottom-Left (300, 520) | 110px | 0-100 | % | Green needle |
| Temperature | Bottom-Right (700, 520) | 110px | 0-120 | °C | Blue needle |

### Zone Definitions

#### Speed Gauge (0-200 km/h)
- Green: 0-120 km/h (Normal)
- Orange: 120-160 km/h (Caution)
- Red: 160-200 km/h (High)

#### RPM Gauge (0-8000)
- Green: 700-4000 RPM (Normal)
- Orange: 4000-6000 RPM (High)
- Red: 6000-8000 RPM (Redline)

#### Fuel Gauge (0-100%)
- Red: 0-20% (Critical)
- Orange: 20-50% (Low)
- Green: 50-100% (Normal)

#### Temperature Gauge (0-120°C)
- Green: 60-90°C (Normal)
- Orange: 90-110°C (Hot)
- Red: 110-120°C (Critical)

## Sample Data

The `donnees_dashboard.csv` file contains 98 seconds of simulated driving data with the following metrics:

- Time progression from 1-98 seconds
- Speed variations between 3-200 km/h
- Fuel consumption data
- RPM ranges from ~842 to ~7875
- Temperature readings between 60-120°C
- Fuel level fluctuations

This data can be used for:
- Testing and validation
- Historical data visualization
- Analytics and reporting features

## Development Guidelines

### Code Structure

The application follows a functional programming approach:

1. **Initialization**: Set up Tkinter root window and canvas
2. **Gauge Drawing**: `draw_gauge()` function handles all gauge rendering
3. **Update Loop**: `update_dashboard()` manages the animation loop

### Adding New Gauges

To add a new gauge, call `draw_gauge()` with appropriate parameters:

```
python
draw_gauge(canvas, x, y, radius, value, max_value, label, color, zones)
```

### Modifying Update Interval

Change the update frequency by modifying the `root.after()` call:

```
python
root.after(1000, update_dashboard)  # 1000ms = 1 second
```

### Using CSV Data

To use the CSV data instead of random values:

```
python
import csv

# Read CSV data
with open('donnees_dashboard.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        speed = int(row['Vitesse (km/h)'])
        # ... read other values
```

## Future Improvements

Consider adding the following enhancements:

1. **CSV Data Integration**
   - Load and display real data from `donnees_dashboard.csv`
   - Playback functionality for recorded drives

2. **Additional Gauges**
   - Oil pressure gauge
   - Battery voltage gauge
   - Transmission gear indicator

3. **Interactive Features**
   - Click to pause/resume simulation
   - Manual value input controls
   - Alarm/alert system for critical values

4. **Visual Enhancements**
   - Speedometer digital display
   - Icon-based indicators
   - Gauge animations and transitions

5. **Data Logging**
   - Record current dashboard values
   - Export to CSV
   - Trip analysis features

6. **Responsive Design**
   - Scalable window size
   - Different theme options

## License

This project is provided as-is for educational and demonstration purposes.

---

*Project created with Python and Tkinter*
