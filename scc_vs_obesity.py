import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder



# Define the function
def sccVSobesity():

    # Load the CSV file
    df = pd.read_csv("Obesity prediction.csv")
    
    # Encode the obesity levels into numerical data
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Drop rows with missing values
    df = df.dropna()

    # Print unique values of SCC column
    print(df['SCC'].unique())

    # Creation of box plot - SCC VS Obesity Levels
    plt.figure(figsize=(10,6))
    sns.boxplot(x='SCC', y='Obesity_encoded', data=df, palette="Set2")
    plt.title('Obesity Levels by SCC (Calorie Monitoring)', fontsize=16)
    plt.xlabel('SCC (Monitoring Calories)', fontsize=12)
    plt.ylabel('Obesity Level (Encoded)', fontsize=12)
    plt.show()

    # Creation of bar chart - SCC VS Obesity Levels
    plt.figure(figsize=(10, 6))
    sns.countplot(x=df['SCC'], hue=df['Obesity'], palette="coolwarm")
    plt.xlabel("SCC")
    plt.ylabel("Count")
    plt.title("Obesity levels when monitoring amount of calories consumed")
    plt.legend(title="Obesity Level", bbox_to_anchor=(1, 1))
    plt.show()