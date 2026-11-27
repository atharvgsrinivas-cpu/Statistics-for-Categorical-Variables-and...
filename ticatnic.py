import pandas as pd
import numpy as np

data = pd.DataFrame({
    "name": ["Alice", "Bob", "Niyati", "David", "Vihaan"],
    "ticket": [1, 2, 3, 4, 5],
    "cabin": ["A", "B", "C", "D", "E"],
    "Gender": ["Female", "Male", "Female", "Male", "Male"],
    "Embarked": ["S", "C", "Q", "S", "C"],

})

print(data.head())

print(data.dtypes)

nominal_cat = ["name", "ticket", "cabin", ]
ordinal_cat = ["Gender", "Embarked"]

print(data['Gender'].value_counts())

gender_categories = ['Female', 'Male']
data['Gender'] = pd.Categorical(data['Gender'], categories=gender_categories, ordered=True)


merdian_index = np.median(data['Gender'].cat.codes)
print(data['Embarked'].value_counts())

embarked_categories = ['S', 'C', 'Q']
data['Embarked'] = pd.Categorical(data['Embarked'], categories=embarked_categories, ordered=True)

median_index = np.median(data['Embarked'].cat.codes)
print("Median Embarked:", embarked_categories[int(median_index)])

