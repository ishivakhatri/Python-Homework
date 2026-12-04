
# Software Bug Tracking System 

# Requirements 

# Ask the user to enter the project name, bug ID, and bug description. 
# Ask for the bug severity score (1–5). 
# Ask for the estimated hours required to fix the bug. 
# Ask for the devecoloper's hourly rate. 
# Ask whether the bug is reproducible (yes or no). 
# Calculate the estimated fixing cost. 
# Calculate testing time as 25% of the fixing hours. 
# Calculate the total estimated development time and cost, including testing. 
# Use comparison operators to determine whether: 
# The bug is critical (severity ≥ 4). 
# Fixing the bug requires more than 8 hours. 
# Total estimated cost exceeds $1,000. 
# The bug requires urgent attention (critical and reproducible). 
# Display a formatted bug report using f-strings.

#solution

project_name = input("Enter project name: ")
bug_id = input("Enter bug ID: ")
bug_description = input("Enter bug description: ")

severity = int(input("Enter bug severity (1-5): "))

fixing_hours = float(input("Enter estimated fixing hours: "))

hourly_rate = float(input("Enter developer hourly rate ($): "))

reproducible = input("Is the bug reproducible? (yes/no): ").lower()


fixing_cost = fixing_hours * hourly_rate

testing_hours = fixing_hours * 0.25

total_hours = fixing_hours + testing_hours
total_cost = total_hours * hourly_rate
critical = severity >= 4
more_than_8_hours = total_hours > 8
cost_exceeds_1000 = total_cost > 1000
urgent_attention = critical and reproducible == "yes"


print("\n BUG REPORT")

print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")

print(f"Severity Score: {severity}")
print(f"Reproducible: {reproducible}")

print("\n- COST DETAILS")

print(f"Fixing Hours: {fixing_hours:.2f}")
print(f"Testing Hours: {testing_hours:.2f}")
print(f"Total Development Hours: {total_hours:.2f}")

print(f"Hourly Rate: ${hourly_rate:.2f}")
print(f"Fixing Cost: ${fixing_cost:.2f}")
print(f"Total Estimated Cost: ${total_cost:.2f}")

print("\nBUG ANALYSIS:")

print(f"Is the bug critical? {critical}")
print(f"Requires more than 8 hours? {more_than_8_hours}")
print(f"Cost exceeds $1000? {cost_exceeds_1000}")
print(f"Requires urgent attention? {urgent_attention}")