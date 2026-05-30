import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl #LIBRARIES IMPORTED
import seaborn as sb
#READ THE FILE AND STORING THE DATA INTO A VARIABLE
df = pd.read_csv("Obesity prediction.csv")

#CREATE A FUNCTION TO BE CALLING IN THE MENU
def plot_mtransVSweight():

    #COLLECTING ONLY 'NORMAL WEIGHT' INFORMATION AND STORING THE VALUE INTO A VARIABLE
    normal_weight_df = df[df['Obesity'] == 'Normal_Weight']

    #CREATION AND CUSTOMIZATION OF THE PLOT
    sb.set_style("ticks")
    plt.figure(figsize=(12, 8))
    sb.barplot(data=normal_weight_df, x='MTRANS', y='Weight', palette='bright')
    plt.title("Does transportation method affect in people's weight?", fontsize=15)
    plt.xlabel('Transportation method')
    plt.ylabel('Weight (kg)')
    plt.show()