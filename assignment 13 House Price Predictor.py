import pandas as pd
from sklearn.linear_model import LinearRegression
data = pd.read_csv("assignment 13.csv")
X = data[["Size"]]
y = data["Price"]
model = LinearRegression()
model.fit(X, y)
size = int(input("Enter house size: "))
predicted_price = model.predict(pd.DataFrame([[size]], columns=["Size"]))

print("Predicted Price:", int(predicted_price[0]))
