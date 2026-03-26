import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("assignment 9 data.csv")
plt.bar(data["Name"], data["Marks"])
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()
plt.pie(data["Marks"], labels=data["Name"], autopct='%1.1f%%')
plt.title("Marks Distribution - Pie Chart")
plt.show()
plt.hist(data["Marks"], bins=5)
plt.title("Marks Distribution - Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()


Data Story:

The data shows that most students scored between 80 and 90 marks. 
Jo has the highest score, while Madhu has the lowest. 
The bar chart clearly compares individual performance, the pie chart shows contribution
of each student, and the histogram indicates that marks are mostly clustered in the higher
range.
