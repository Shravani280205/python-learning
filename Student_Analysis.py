import numpy as np
import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "Rohit"],
    "Python": [80, 65, 90, 45, 70],
    "DBMS": [75, 70, 85, 50, 80],
    "DSA": [85, 60, 95, 40, 75]
}

df = pd.DataFrame(data)

print(df)
