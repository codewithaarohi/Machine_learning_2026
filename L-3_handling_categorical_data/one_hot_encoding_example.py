import pandas as pd

df = pd.read_csv('dataset/customer_purchase_prediction.csv')

# print(df.head())

# print(df.shape)

# print(df.info())

nominal_columns = [
    'Gender',
    'City'
]

from sklearn.preprocessing import OneHotEncoder

nominal_encoder = OneHotEncoder(
    handle_unknown='ignore',
    sparse_output=False
)

encoded_data = nominal_encoder.fit_transform(
    df[nominal_columns]
)

print(encoded_data)

encoded_df = pd.DataFrame(
    encoded_data,
    columns=nominal_encoder.get_feature_names_out(nominal_columns),
    index=df.index
)

print(encoded_df)