import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.DataFrame({
    "passengerID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Survival": [0, 1, 1, 0, 1, 0, 1, 0, 1, 0],
    "pclass": [3, 1, 2, 3, 1, 2, 3, 1, 2, 3],
    "Age": [22, 38, 26, 35, 28, 2, 30, 25, 40, 18],
    "sibsp": [0, 1, 0, 1, 0, 0, 1, 0, 1, 0],
    "parch": [0, 0, 0, 0, 0, 1, 1, 0, 1, 0],
    "Fare": [7.25, 71.2833, 7.925, 53.1, 8.05, 21.075, 11.1333, 30.0708, 16.7, 7.75],
    "Gender": ["male", "female", "female", "male", "female", "male", "female", "male", "female", "male"],
    "Embarked": ["S", "C", "Q", "S", "C", "S", "Q", "C", "S", "Q"],
})


print(data.head(5))

minimum_age = data['Age'].min()
print("Minimum age:", minimum_age)

maximum_age = data['Age'].max()
print("Maximum age:", maximum_age)

bins = [0, 10, 20, 30, 40, 50]

age_labels = ['young','young - adult', 'adult', 'middle-aged', 'middle-aged - senior']

data['binned_age'] = pd.cut(data['Age'], bins=bins, labels=age_labels,)

print(data[['binned_age','Age']].head())

data['binned_age'].value_counts().plot(kind='bar')

plt.title('Binned Age Distribution')
plt.xlabel('Age Groups')
plt.ylabel('Count')
plt.show()

labels = ['passengerID', 'Survival', 'pclass', 'Age', 'sibsp', 'parch', 'Fare', 'Gender', 'Embarked']

for label in labels:
    print('distribution of', label)

    sns.histplot(data[label], kde=(pd.api.types.is_numeric_dtype(data[label])),)
    plt.title(f'Distribution of {label}')
    plt.tight_layout()
    plt.show()

    if pd.api.types.is_numeric_dtype(data[label]):
        print('skewness:', data[label].skew())

data['log_sibsp'] = np.log1p(data['sibsp'])
data['log_parch'] = np.log1p(data['parch'])
data['log_fare'] = np.log1p(data['Fare'])

print(data[["sibsp", "log_sibsp", "parch", "log_parch", "Fare", "log_fare"]].head())