

import matplotlib.pyplot as plt


# Step 1: Define data
students = ['Alice', 'Bob', 'Charlie', 'David', 'Eva']
scores = [85, 90, 78, 88, 95]

# Step 2: Create bar graph
plt.bar(students, scores, color='skyblue')

# Step 3: Add labels and title
plt.xlabel('Students')
plt.ylabel('Scores')
plt.title('Student Scores in Mathematics')

# Step 4: Show the graph
plt.show()