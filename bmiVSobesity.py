import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from scipy.stats import spearmanr

# Load the CSV file
df = pd.read_csv("Obesity prediction.csv")

def plot_bmi_vs_obesity():
    # Calculate BMI
    df['BMI'] = df['Weight'] / (df['Height'] ** 2)

    # Encode obesity levels into numerical values
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Scatter Plot: BMI vs Obesity Level
    plt.figure(figsize=(10, 10))
    sns.scatterplot(x=df['BMI'], y=df['Obesity_encoded'])
    plt.xlabel("BMI")
    plt.ylabel("Encoded Obesity Level")
    plt.title("Scatter Plot: BMI vs Obesity Level")
    plt.show()

    # Box Plot: BMI distribution across obesity categories
    plt.figure(figsize=(10, 10))
    sns.boxplot(x=df['Obesity'], y=df['BMI'])
    plt.xticks(rotation=45)
    plt.xlabel("Obesity Level")
    plt.ylabel("BMI")
    plt.title("Box Plot: BMI Distribution Across Obesity Levels")
    plt.show()

    # Spearman Correlation Test
    correlation, p_value = spearmanr(df['BMI'], df['Obesity_encoded'])
    print(f"Spearman Correlation: {correlation}, P-value: {p_value}")