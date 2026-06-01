import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset (since real file is empty)
data = {
    "Weather": ["Clear", "Rain", "Clear", "Fog", "Rain", "Clear"],
    "Hour": [8, 9, 17, 20, 18, 7],
    "Road": ["Dry", "Wet", "Dry", "Foggy", "Wet", "Dry"]
}

df = pd.DataFrame(data)

# Weather analysis
df["Weather"].value_counts().plot(kind="bar", title="Weather Impact")
plt.savefig("weather_accidents.png")
plt.show()

# Hour analysis
df["Hour"].value_counts().sort_index().plot(kind="bar", title="Time Analysis")
plt.savefig("hour_accidents.png")
plt.show()

# Road analysis
df["Road"].value_counts().plot(kind="bar", title="Road Condition")
plt.savefig("road_accidents.png")
plt.show()