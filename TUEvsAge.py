import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from scipy.stats import spearmanr 
import numpy as np



def tueVSage():
    df = pd.read_csv("Obesity prediction.csv")

    df = df.dropna()

    # Categorise Ages (groups)
    age_bins = [0, 10, 20, 30, 40, 50, 60, 70, 80]
    age_labels = ['<10', '10-20', '20-30', '30-40', '40-50', '50-60', '60-70', '70<']
    df['Age_group'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels, right=False)

    # Normalise TUE
    df['TUE_normalised'] = (df['TUE'] - df['TUE'].min()) / (df['TUE'].max() - df['TUE'].min())

    # Calculate average TUE by Age Group
    avg_tue_by_age = df.groupby('Age_group')['TUE_normalised'].mean()

    # Plot Bar Chart
    plt.figure(figsize=(8, 5))
    avg_tue_by_age.plot(kind='bar', color='skyblue')
    plt.title("Bar Chart: Average TUE by Age Group")
    plt.xlabel("Age Group")
    plt.ylabel("Average TUE (Normalized)")
    plt.xticks(rotation=45)
    plt.grid(axis='y')
    plt.show()
