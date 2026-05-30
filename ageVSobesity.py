import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from scipy.stats import spearmanr


# Load the CSV file
df = pd.read_csv("Obesity prediction.csv")

def plot_age_vs_obesity():
    # Define Age Groups
    bins = [0, 12, 19, 35, 50, 100]  # Age ranges
    labels = ['Child', 'Teen', 'Young Adult', 'Middle Age', 'Senior']
    df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels, right=False)

    # Encode obesity levels into numerical values
    label_encoder = LabelEncoder()
    df['Obesity_encoded'] = label_encoder.fit_transform(df['Obesity'])

    # Box Plot: Obesity Level vs Age Group
    plt.figure(figsize=(10, 10))
    sns.boxplot(x=df['Age_Group'], y=df['Obesity_encoded'], palette="coolwarm")
    plt.xlabel("Age Group")
    plt.ylabel("Encoded Obesity Level")
    plt.title("Box Plot: Obesity Level Across Different Age Groups")
    plt.xticks(rotation=45)
    plt.show()

    # Bar Chart: Count of Obesity Levels in Each Age Group
    plt.figure(figsize=(10, 10))
    sns.countplot(x=df['Age_Group'], hue=df['Obesity'], palette="coolwarm")
    plt.xlabel("Age Group")
    plt.ylabel("Count")
    plt.title("Distribution of Obesity Levels Across Age Groups")
    plt.xticks(rotation=45)
    plt.legend(title="Obesity Level", bbox_to_anchor=(1, 1))
    plt.show()

    # Compute Spearman Correlation between Age and Obesity Level
    correlation, p_value = spearmanr(df['Age'], df['Obesity_encoded'])
    print(f"Spearman Correlation: {correlation}, P-value: {p_value}")
