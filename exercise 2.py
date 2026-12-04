# Question 2 (Grade Classifier)

# Objective: Create a program that takes students' scores as input and assigns a grade
# based on the score. The grades should be A, B, C, D, or F.
# Requirements:
# • Ask for user input(format: [score1,score2,score3,…])
# • Utilize a list to store scores and their corresponding grades.
# • Iterate over the list of scores using a loop.
# • Use comparison operators within conditional statements to determine the
# appropriate grade for each score.
# • Print each student's score (keep 1 place after point) along with their respective grade.
# A: 90 and above
# B: 80 to 89
# C: 70 to 79
# D: 60 to 69
# F: below 60

#Answer_program

# Ask user to enter multiple scores
user_input = input("Enter student scores separated by commas: ")

# Convert input into a list of scores
scores = [float(score) for score in user_input.split(",")]

# Create an empty list to store scores and grades
results = []

# Iterate through each score
for score in scores: 

    # Determine the grade
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"

    # Store score and grade in the list
    results.append([score, grade])

# Display the results
print("STUDENT GRADE RESULTS")

for result in results:
    print(f"Score: {result[0]:.1f} | Grade: {result[1]}")
