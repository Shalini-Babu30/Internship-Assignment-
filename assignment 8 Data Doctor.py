import pandas as pd
data = pd.read_csv("assignment 8 unclean.csv")
print("Original Data:\n", data)
data["Marks"].fillna(data["Marks"].mean(), inplace=True)
data = data.drop_duplicates()
data["Name"] = data["Name"].str.capitalize()
data["City"] = data["City"].str.capitalize()
print("\nCleaned Data:\n", data)


Why Data Cleaning Matters:
1. Improves data quality and accuracy.
2. Removes errors and inconsistencies.
3. Helps in better analysis and decision making.
4. Avoids incorrect results due to missing or duplicate data.
5. Makes the dataset more reliable.
