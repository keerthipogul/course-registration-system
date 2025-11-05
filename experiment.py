import numpy as np

data = np.genfromtxt(
    r'C:\Users\pichu\OneDrive\Desktop\New.csv', delimiter=',',  dtype=str, skip_header=1  
)
# print ("Loaded Data")
print(data)
