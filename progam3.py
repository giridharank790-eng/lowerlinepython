# Function to calculate total marks
def total_marks(python, ml, java):
    total = python + ml + java
    return total

# Function to calculate percentage
def percentage_marks(total):
    percentage = (total / 300) * 100
    return percentage

# Function to calculate grade
def grade(per):
    if per >= 90:
        return "A grade"
    elif per >= 80:
        return "B grade"
    elif per >= 70:
        return "C grade"
    else:
        return "Fail"

# Main program
python = int(input("Enter the Python marks: "))
ml = int(input("Enter the ML marks: "))
java = int(input("Enter the Java marks: "))

total = total_marks(python, ml, java)
per = percentage_marks(total)
result = grade(per)

print("Total marks:", total)
print("Percentage:", per)
print("Grade:", result)
