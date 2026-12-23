# Dublin Docklands Fintech & Tech Hub Mobility Analytics 🇮🇪

## Overview
An end-to-end data analytics pipeline evaluating multi-modal transit congestion across Dublin's Grand Canal Dock corporate hub. Processes **46,080** 15-minute operating-hour commuter records (180 days × 06:00–21:45 across Luas Red Line, DART Grand Canal Dock, Dublin Bus 15b, and Dublinbikes) to pinpoint morning/evening peak bottleneck windows and capacity stress.

## Visualizations
![Commuter Trends](docklands_commute_trends.png)

## Key Insights
* **Peak Congestion Windows:** Weekday corporate commuter traffic peaks sharply during **08:00–09:30** and **17:00–18:30**, triggering station occupancy rates above **85%**.
* **Mode Vulnerability:** DART and Luas Red Line absorb the largest share of peak commuter movement, representing primary capacity bottlenecks.

## Tech Stack
* **Language:** Python 3.10+ (Pandas, NumPy, Matplotlib, Seaborn)
* **Database:** PostgreSQL (`sql/schema.sql`, `sql/mobility_analytics.sql` with window functions & bottleneck ranking)

## Repository Structure
```text
.
├── sql/
│   ├── schema.sql                    # PostgreSQL table DDL & indexes
│   └── mobility_analytics.sql        # Mode share & congestion window-function queries
├── generate_data.py                  # 180-day operating-hours transit simulator
├── analyze_and_plot.py               # Weekday peak aggregation & chart generator
├── docklands_mobility.csv            # Generated 15-minute transit interval dataset
├── docklands_commute_trends.png      # Commuter bottleneck visualization
├── requirements.txt
└── README.md
```

## How to Run Locally
```bash
git clone https://github.com/sudo-khan/docklands-mobility-analytics.git
cd docklands-mobility-analytics
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python generate_data.py
python analyze_and_plot.py
```
