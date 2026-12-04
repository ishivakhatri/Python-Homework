
# Question 1

# Requirements:
# •Build a BMI (Body Mass Index) calculator that computes the BMI score based on
# a person's weight and height.
# •Use conditional statements to interpret the BMI score into categories such as
# Underweight, Normal weight, Overweight, and Obese.
# •Set the BMI classification thresholds as follows:
# - Underweight: less than 18.5
# - Normal weight: 18.5 to 24.9
# - Overweight: 25 to 29.9
# - Obese: 30 or more
# •Print out the person's BMI score and interpretation.


# answer_program

# BMI Calculator and Interpretation

# Get weight and height from the user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)

# Interpret BMI using conditional statements
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

# Display the result
print("BMI RESULT ")
print(f"Your BMI is: {bmi:.4f}")
print(f"Your BMI Category is: {category}")