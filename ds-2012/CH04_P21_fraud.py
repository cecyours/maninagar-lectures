import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
vela = pd.DataFrame({
 "amount": [18, 22, 25, 19, 30, 28, 21, 24, 16, 27, 420, 390, 23, 20, 26, 410],
 "hour": [11, 12, 10, 14, 9, 13, 11, 15, 10, 12, 2, 3, 14, 11, 13, 1],
 "foreign": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1],
 "fraud": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1],
})

print(round(vela["fraud"].mean(), 3))
print(round(accuracy_score(vela["fraud"], [0] * len(vela)), 3))

X = vela[['amount','hour','foreign']]
y=vela['fraud']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.25,shuffle=True)

model = LogisticRegression()
model.fit(X_train,y_train)

pred= model.predict(X_test)

print(accuracy_score(y_test,pred))