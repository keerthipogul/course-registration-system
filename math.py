# Program to plot y = x² using Matplotlib

import matplotlib.pyplot as plt
import numpy as np

# Generate x values from -10 to 10
x = np.linspace(-10, 10, 100)   # 100 points between -10 and 10
y = x ** 2                      # y = x²

# Plot the graph
plt.plot(x, y, color='green', linewidth=2)

# Add labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Plot of y = x²')

# Add grid for better readability
plt.grid(True)

# Display the plot
plt.show()
