import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

def familyHistory():
    # Load the CSV file
    df = pd.read_csv("Obesity prediction.csv")

    # Encode the obesity column
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Encode family history as boolean
    df['family_history'] = df['family_history'].map({'yes': 1, 'no': 0})

    # Visualize the data
    plt.figure(figsize=(8, 6))
    sns.barplot(x=df['family_history'], y=df['Obesity_encoded'], estimator='mean', palette='coolwarm')
    plt.xticks([0, 1], ['No family history', 'Family history'])
    plt.xlabel("Existance of Family History")
    plt.ylabel("Average Obesity Level (Encoded)")
    plt.title("Average Obesity Level by Family History")
    plt.ylim(0, df['Obesity_encoded'].max() + 1)
    plt.show()