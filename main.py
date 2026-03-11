# ukol_1
# autor: Ladislav Simon

import seaborn as sea
import matplotlib.pyplot as plt

PATH = "/data/V1.csv"




plt.figure(figsize=(10,8))
sea.scatterplot(data=dataset, x=x_axis, y=y_axis, hue=hue, palette="spectral")
plt.title("Example graph of custom data")
plt.show