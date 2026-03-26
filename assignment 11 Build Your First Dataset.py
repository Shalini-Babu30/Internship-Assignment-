import pandas as pd
data = pd.read_csv("assignment 11.csv")
print("Dataset:\n", data)
print("\nAverage Marks:", data["Marks"].mean())



Features: StudyHours
Label: Marks

Prediction:
As study hours increase, marks also increase. 
This shows a positive relationship between study hours and marks.

