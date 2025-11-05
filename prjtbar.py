import matplotlib.pyplot as plt

# Data
students = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"]
attendance = [85, 90, 78, 65, 70, 95, 88, 60, 92, 75]

# Set colors: Red if < 75, else Green
colors = ['red' if a < 75 else 'green' for a in attendance]

# Create bar plot
plt.bar(students, attendance, color=colors)

# Add labels and title
plt.title("Student Attendance Percentage")
plt.xlabel("Students")
plt.ylabel("Attendance (%)")

# Add horizontal line at 75% threshold
plt.axhline(75, color='blue', linestyle='--', label='Minimum Required (75%)')

# Add legend
plt.legend()

# Show the plot
plt.show()
