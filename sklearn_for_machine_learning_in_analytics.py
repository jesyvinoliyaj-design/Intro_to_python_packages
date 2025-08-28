from sklearn.linear_model import LinearRegression 
import numpy as np 
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1) 
y = np.array([10, 20, 30, 40, 50]) 
model = LinearRegression() 
model.fit(X, y) 
print("Predicted Value for 6:", model.predict([[6]]))