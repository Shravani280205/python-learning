# Case Study 1:  Problem Statement

# Install Required Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Using the iris dataset:
# Load the Iris Dataset
iris = load_iris(as_frame=True)

df = iris.frame

df = df.rename(columns={
    "sepal length (cm)": "sepal_length",
    "sepal width (cm)": "sepal_width",
    "petal length (cm)": "petal_length",
    "petal width (cm)": "petal_width"
})

df["species"] = df["target"].map({
    0: "setosa",
    1: "versicolor",
    2: "virginica"
})

df = df.drop(columns=["target"])

print(df.head())

# 1.	Convert the sepal_length column of the Iris dataset into a NumPy array. 
# Display the first five elements and the shape of the resulting array (2M)
sepal = np.array(df["sepal_length"])

print("First five elements:")
print(sepal[:5])

print("Shape:")
print(sepal.shape)

# 2.	Using Pandas, perform the following operations: (5 M)
# a. Filter all records where petal_length is greater than 4.5.
filtered_df = df[df["petal_length"] > 4.5]

# 2. b. Display the filtered records.
print(filtered_df)

# c. Count the number of flowers belonging to each species in the filtered dataset.
print(filtered_df["species"].value_counts())

# 3.	Calculate the following statistical measures for all four numerical columns using NumPy: (5 M)
# a. Mean
# b. Median
# c. Standard deviation
#Step 1: Select numerical columns
numeric_data = df[
    ["sepal_length", "sepal_width",
     "petal_length", "petal_width"]
]
# Step 2: Convert data into NumPy array
arr = np.array(numeric_data)

# Step 3: Calculate Mean
mean = np.mean(arr, axis=0)

# Step 4: Calculate Median
median = np.median(arr, axis=0)

# Step 5: Calculate Standard Deviation
std = np.std(arr, axis=0)

# Step 6: Store results in Pandas DataFrame
stats = pd.DataFrame(
    [mean, median, std],

    index=["Mean", "Median", "Standard Deviation"],

    columns=[
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width"
    ]
)

print(stats)

# Store the calculated results in a Pandas DataFrame and display the statistical summary. Perform species-wise analysis using Pandas.(5 M)
# a. Group the dataset based on the species column.
grouped = df.groupby("species")

# b. Calculate the average sepal length, sepal width, petal length and petal width for  each species.
average = grouped[
    ["sepal_length", "sepal_width",
     "petal_length", "petal_width"]
].mean()

print(average)

# c. Identify the species having the highest average petal length.
highest = average["petal_length"].idxmax()

print("Species with highest average petal length:", highest)


# 4.	Create a bar graph to compare the average petal length of the three species of Iris flowers. (8M)
# a.	Calculate the average petal length for each species using Pandas.
petal_avg = df.groupby("species")["petal_length"].mean()

print(petal_avg)

# b.	Create a bar graph using Matplotlib.
# c.	Display different colours for each species.
# d.	Add a suitable title, X-axis label, Y-axis label.

plt.bar(
    petal_avg.index,
    petal_avg.values,
    color=["red", "green", "blue"]
)

plt.title("Average Petal Length of Iris Species")

plt.xlabel("Species")

plt.ylabel("Average Petal Length (cm)")

plt.show()

