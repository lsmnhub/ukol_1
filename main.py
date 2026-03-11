# ukol_1
# autor: Ladislav Simon
# date: 11Mar2026
# %%

import seaborn as sea
import matplotlib.pyplot as plt
import pandas as pd

PATH = "data/V1.csv"

dataset = pd.read_csv(PATH)
x_axis = "temperature_C"
y_axis = "consumption_kWh_100km"
hue = "model"

plt.figure(figsize=(10,8))
sea.scatterplot(data=dataset, x=x_axis, y=y_axis, hue=hue, palette="Spectral")
plt.title("Electric car consumption vs. temperature")
plt.show
# %%
