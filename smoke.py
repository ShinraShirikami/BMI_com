import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
# Load the CSV file
df = pd.read_csv("Obesity prediction.csv")

def smoking():
    # Encode the obesity column
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Encode SMOKE as boolean
    df['SMOKE'] = df['SMOKE'].map({'yes': 1, 'no': 0})

    # Visualize the data
    plt.figure(figsize=(8, 6))
    sns.barplot(x=df['SMOKE'], y=df['Obesity_encoded'], estimator='mean', palette='coolwarm')
    plt.xticks([0, 1], ['Non-Smoker', 'Smoker'])
    plt.xlabel("Smoking Status")
    plt.ylabel("Average Obesity Level (Encoded)")
    plt.title("Average Obesity Level by Smoking Status")
    plt.ylim(0, df['Obesity_encoded'].max() + 1)
    plt.show()