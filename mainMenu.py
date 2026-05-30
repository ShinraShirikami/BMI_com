import loadQuestions
import ageVSobesity
import alcohol_vs_obesity
import bmiVSobesity
import family_history
import Obesity_vs_FoodConsumption
import Obesity_vs_PhysicalActivity
import scc_vs_obesity
import smoke
import transportation_method_normal_weight
import TUEvsAge
import TUEvsObesity
import weight_daily_meals_barplot

list=["1","2","3","4","5","6","7","8","9","10","11","12","Q","Quit"]
loadQuestions.questions.loadQuestions()
userInput=input("Select to proceed: ")
while not (userInput.lower() == "quit" or userInput.lower() == "q"):
    if userInput == "1":
        print("Does smoking impact obesity?")
        smoke.smoking()
    elif userInput == "2":
        print("Does family history impact obesity?")
        family_history.familyHistory()
    elif userInput == "3":
        print("Does alcohol consumption impact obesity?")
        alcohol_vs_obesity.calcVSobesity()
    elif userInput == "4":
        print("Does monitoring caloric intake lead to lower obesity levels?")
        Obesity_vs_FoodConsumption.foodConsumption()
    elif userInput == "5":
        print("Does BMI impact obesity?")
        bmiVSobesity.plot_bmi_vs_obesity()
    elif userInput == "6":
        print("Does being in a specific age group increase the likelihood of obesity?")
        ageVSobesity.plot_age_vs_obesity()
    elif userInput == "7":
        print("Does TUE impact obesity levels?")
        TUEvsObesity.tueVSobesity()
    elif userInput == "8":
        print("Does TUE differ by age?")
        TUEvsAge.tueVSage()
    elif userInput == "9":
        print("Does snacking frequency impact obesity?")
        scc_vs_obesity.sccVSobesity()
    elif userInput == "10":
        print("Does physical activity impact obesity?")
        Obesity_vs_PhysicalActivity.obesity_vs_physical_activity()
    elif userInput == "11":
        print("Does transportation method affect people's weight?")
        transportation_method_normal_weight.plot_mtransVSweight()
    elif userInput == "12":
        print("Does daily meals quantity impact on people's weight?")
        weight_daily_meals_barplot.plot_ncpVSweight()
    elif userInput.lower() == "q":
        print("Exiting the program...")
        break
    elif userInput.lower() == "quit":
        print("Exiting the program...")
        break
    else:
        print("Invalid input, please try again.")
    loadQuestions.questions.loadQuestions()
    userInput=input("Select to proceed: ")   
    