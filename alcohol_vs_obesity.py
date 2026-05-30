import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
 

# Define the function
def calcVSobesity():
    # Load the CSV file
    df = pd.read_csv("Obesity prediction.csv")

    # Encode the obesity levels into numerical data
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Drop rows with missing values
    df = df.dropna()

    # Print unique values of CALC column
    print(df['CALC'].unique())

    # Creation of bar plot - CALC VS Obesity Levels
    plt.figure(figsize=(10, 6))
    sns.barplot(x=df['CALC'], y=df['Obesity_encoded'], palette="coolwarm")
    plt.title('Average Obesity Level by Alcohol Consumption Frequency (CALC)')
    plt.xlabel('Alcohol Consumption Frequency (CALC)')
    plt.ylabel('Average Obesity Level (Encoded)')
    plt.ylim(0, df['Obesity_encoded'].max() + 1)
    plt.show()

    # Creation of bar chart - CALC VS Obesity Levels
    plt.figure(figsize=(10, 6))
    sns.countplot(x=df['CALC'], hue=df['Obesity'], palette="coolwarm")
    plt.xlabel("CALC")
    plt.ylabel("Count")
    plt.title("Obesity levels considering CALC")
    plt.legend(title="Obesity Level", bbox_to_anchor=(1, 1))
    plt.show()