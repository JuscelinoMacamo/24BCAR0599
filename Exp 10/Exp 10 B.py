import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("data.csv")

plt.figure()
data.plot()
plt.title("Line Plot")
plt.show()

plt.figure()
data.head().plot(kind='bar')
plt.title("Bar Chart")
plt.show()

plt.figure()
data.hist()
plt.title("Histogram")
plt.show()

plt.figure()
plt.scatter(data.iloc[:, 0], data.iloc[:, 1])
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Scatter Plot")
plt.show()