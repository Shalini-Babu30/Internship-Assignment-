import pandas as pd
data = pd.read_csv("students.csv")
print("Top Rows:\n", data.head())
print("\nColumn with highest average:")
print(data.mean(numeric_only=True))
print("\nMissing values:\n", data.isnull().sum())



Insights:

1. The highest marks in the dataset is 92.
2. The average marks is around 86.
3. All students have similar age group between 19–22.
4. There are no missing values in the dataset.
5. The dataset contains basic student information like name, marks, and age.
