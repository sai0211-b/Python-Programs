import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv("tips.csv")

# Create a scatter plot
plt.scatter(data['day'], data['tip'])
plt.title("Scatter Plot")
plt.xlabel('Day')
plt.ylabel('Tip')
plt.show()
