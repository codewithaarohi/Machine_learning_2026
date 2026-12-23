import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer

df = pd.read_csv("dataset/laptop_missing_values.csv")
print(df.head())

print(df.info())

X = df.drop(columns=["Laptop_ID", "Category"])

y = df["Category"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining data shape:", X_train.shape)
print("Testing data shape:", X_test.shape)


numerical_columns = [
    "RAM_GB",
    "GPU_Memory_GB",
    "Price_INR"
]

categorical_columns = [
    "Brand"
]

num_imputer = SimpleImputer(strategy="median")

cat_imputer = SimpleImputer(strategy="most_frequent")


X_train[numerical_columns] = num_imputer.fit_transform(
    X_train[numerical_columns]
)

X_train[categorical_columns] = cat_imputer.fit_transform(
    X_train[categorical_columns]
)


X_test[numerical_columns] = num_imputer.transform(
    X_test[numerical_columns]
)

X_test[categorical_columns] = cat_imputer.transform(
    X_test[categorical_columns]
)


X_full = pd.concat([X_train, X_test]).sort_index()
y_full = pd.concat([y_train, y_test]).sort_index()
df_final = df.loc[X_full.index, ["Laptop_ID"]].join(X_full).join(y_full)
df_final.to_csv(
    "dataset/laptop_cleaned.csv",
    index=False
)