import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder



def foodConsumption():
    # Load the CSV file
    df = pd.read_csv("Obesity prediction.csv")
    #encode the obesity and CAEC columns for looking for the realtionship between them
    label_encoder = LabelEncoder()
    df['Obesity level'] = label_encoder.fit_transform(df['Obesity'])
    df['CAEC'] = label_encoder.fit_transform(df['CAEC'])

    #Comparing Obesity Level vs. CAEC (Consumption of Food Between Meals)
    plt.figure(figsize=(10,6))
    sns.countplot(x=df['Obesity'], hue=df['CAEC'], palette="coolwarm")
    plt.xlabel("Obesity Level")
    plt.ylabel("Count")
    plt.title("CAEC (Snacking Frequency) vs Obesity Level")
    plt.legend(title="CAEC")
    plt.show()