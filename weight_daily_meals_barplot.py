import math
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl #LIBRARIES IMPORTED
import seaborn as sb
import numpy as np

#READ THE FILE AND STORING THE DATA INTO A VARIABLE
df = pd.read_csv("Obesity prediction.csv")

#CREATE A FUNCTION TO BE CALLING IN THE MENU
def plot_ncpVSweight():

    #FORMATTED NCP AND WEIGHT TO ROUND THEM UP
    df['NCP']= df['NCP'].apply(lambda x: math.ceil(x))
    df['Weight']=df['Weight'].apply(lambda y: math.ceil(y))

    #CREATION AND CUSTOMIZATION OF THE PLOT
    sb.set_style(style="ticks")
    plt.figure(figsize=(12, 8))
    sb.barplot(data=df, x='NCP', y='Weight', palette='coolwarm')
    plt.title('Weight distribution by Daily Meals quantity (NCP)', fontsize=14)
    plt.xlabel('Number of daily meals (NCP)')
    plt.ylabel('Weight (kg)')
    plt.show()