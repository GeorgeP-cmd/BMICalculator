
# BMIFitness.py: Calculate BMI and provide feedback based on user input.
## This script prompts the user for age, weight, and height, computes the BMI,
## and gives feedback on weight category.
def calculate_bmi(weight, height):
    """Calculate BMI using US units: weight (pounds), height (inches).

    Returns a float. Raises ValueError if inputs can't be converted to float.
    """
    w = float(weight)
    h = float(height)
    bmi = (w / (h ** 2)) * 703
    return bmi


def main():
    """Interactive entry point: prompts for age, weight and height and prints BMI."""
    print("Hello, this is a simple exercise simulator.")
    age = input("Age: ")
    weight = input("Weight (in pounds): ")
    height = input("Height (in inches): ")

    try:
        bmi = calculate_bmi(weight, height)
    except ValueError:
        print("Invalid weight or height. Please enter numeric values.")
        return

    if bmi < 18.5:
        print("You are underweight. your BMI is {:.2f}".format(bmi))
    elif 18.5 <= bmi < 24.9:
        print("You have a normal weight. your BMI is {:.2f}".format(bmi))  
    elif 25 <= bmi < 29.9:
        print("You are overweight. your BMI is {:.2f}".format(bmi))
    else:
        print("You are obese. BMI: {:.2f}".format(bmi)) 




if __name__ == '__main__':
    main()



