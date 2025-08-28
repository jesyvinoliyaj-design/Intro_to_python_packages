import statsmodels.api as sm 
x = [1, 2, 3, 4, 5] 
y = [10, 15, 20, 25, 30] 
X = sm.add_constant(x) # Add intercept 
model = sm.OLS(y, X).fit() 
print(model.summary()) # View regression results