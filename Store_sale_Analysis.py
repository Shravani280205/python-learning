import numpy as np
import pandas as pd

data = {
    "Product": ["Laptop", "Mobile", "Mouse", "Keyboard", "Monitor"],
    "Price": [50000, 20000, 500, 1000, 15000],
    "Quantity": [2, 5, 10, 8, 3]
}

df = pd.DataFrame(data)

print(df)
