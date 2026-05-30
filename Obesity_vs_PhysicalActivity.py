import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder




def obesity_vs_physical_activity():
    # Load the CSV file (fixed path)
    df = pd.read_csv("Obesity prediction.csv")
    
    # Strip column names (in case there are trailing spaces)
    df.columns = df.columns.str.strip()

    # Drop missing values just in case
    df = df.dropna(subset=['FAF', 'Obesity'])

    # Encode the 'Obesity' column
    label_encoder = LabelEncoder()
    df['Obesity level'] = label_encoder.fit_transform(df['Obesity'])
    df['physical activity'] = df['FAF']

    # Bar Plot: Mean physical activity by obesity level
    plt.figure(figsize=(10, 10))
    sns.barplot(x='Obesity level', y='physical activity', data=df, palette="coolwarm")
    plt.xlabel("Obesity Level")
    plt.ylabel("Physical Activity Level (FAF)")
    plt.title("Bar Plot: Obesity Level vs Physical Activity Level (FAF)")
    plt.show()