from sklearn.linear_model import LinearRegression

x = [[1], [2], [3], [4], [5]]
y = [10, 20, 30, 40, 50]

model = LinearRegression()
model.fit(x, y)

result = model.predict([[6]])

print(result)