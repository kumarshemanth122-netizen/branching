import matplotlib.pyplot as plt
import numpy as np

# Sample data
data = [12, 15, 14, 10, 18, 20, 22, 19, 11, 13, 17, 16, 25, 30, 5]

# Create box plot
plt.boxplot(data)

# Add title and labels
plt.title("Box Plot Example")
plt.ylabel("Values")

# Show plot
plt.show()