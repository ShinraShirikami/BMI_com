import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from scipy.stats import spearmanr 
import numpy as np



def tueVSobesity():
    df = pd.read_csv("Obesity prediction.csv")

    label_encoder = LabelEncoder()

    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    df = df.dropna()

    df['TUE_normalised'] = (df['TUE'] - df['TUE'].min()) / (df['TUE'].max() - df['TUE'].min())

    correlation, p_value = spearmanr(df['TUE'], df['Obesity_encoded'])
    print(f"Spearman Correlation: {correlation}, P-value: {p_value}")

    plt.figure(figsize=(8, 5))
    sns.boxplot(x=df['Obesity_encoded'], y=df['TUE_normalised'], palette="coolwarm")
    plt.xlabel("Obesity Level (Encoded )")
    plt.ylabel("Time Using Electronics (TUE)")
    plt.title("Box Plot: TUE vs. Obesity Level")
    plt.yticks(np.arange(0, 1.1, 0.1))
    plt.grid(True)
    plt.show()