import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

df = pd.read_csv('dataset/laptop_dataset.csv')
#print(df.head())

#print(df.shape)

#print(df.info())

print(df['Category'].value_counts())


X = df[['RAM_GB', 'GPU_Memory_GB', 'Price_INR']]

y = df['Category'] # target

print("Input Features:")
print(X.head())

print("\nTarget Variable:")
print(y.head())

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Feature scaling
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

X_test_scaled = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled,y_train)

y_pred = knn.predict(X_test_scaled)

print("\nPredicted Categories:")
print(y_pred)

print("Actual Categories:")
print(y_test.values)

from sklearn.metrics import accuracy_score
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
