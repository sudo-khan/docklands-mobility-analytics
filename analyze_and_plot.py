import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("docklands_mobility.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['hour'] = df['timestamp'].dt.hour

# Filter for weekday commute trends
weekdays_df = df[df['is_weekday'] == 1]

# Aggregate mean passenger volume by hour and transit mode
hourly_mode_summary = weekdays_df.groupby(['hour', 'transit_mode'])['passenger_count'].mean().reset_index()

plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=hourly_mode_summary,
    x='hour',
    y='passenger_count',
    hue='transit_mode',
    linewidth=2.5,
    marker='o'
)

# Highlight morning and evening commute peaks
plt.axvspan(8, 9.5, color='orange', alpha=0.2, label='AM Peak Commute (08:00-09:30)')
plt.axvspan(17, 18.5, color='red', alpha=0.15, label='PM Peak Commute (17:00-18:30)')

plt.title('Dublin Docklands: Multi-Modal Commuter Traffic & Bottleneck Windows', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Hour of Day (06:00 - 22:00)', fontsize=11, fontweight='bold')
plt.ylabel('Average Passenger Count per 15-Min Window', fontsize=11, fontweight='bold')
plt.xticks(range(6, 23))
plt.legend(title='Transit Mode / Peak Window', loc='upper left')

plt.tight_layout()
plt.savefig("docklands_commute_trends.png", dpi=300)
print("Plot successfully saved as 'docklands_commute_trends.png'")