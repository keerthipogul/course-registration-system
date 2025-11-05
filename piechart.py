import matplotlib.pyplot as plt

activities = ['Sleeping', 'Eating', 'Working', 'Studying', 'Exercising']
hours = [8, 2, 8, 4, 2]

plt.pie(hours, labels=activities, autopct='%1.1f%%', startangle=90)

plt.title('Daily Time Distribution')

plt.axis('equal') 
plt.show()
