
# BMI Calculator

print("===== BMI CALCULATOR =====")

try:
    # Get user input
    weight = float(input("Enter your weight (kg): "))
    height = float(input("Enter your height (m): "))

    # Validate input
    if weight <= 0 or height <= 0:
        print("Error: Weight and height must be positive values.")

    else:
        # Calculate BMI
        bmi = weight / (height ** 2)

        # Classify BMI
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        # Display result
        print("\n===== BMI RESULT =====")
        print("Your BMI:", round(bmi, 2))
        print("Category:", category)

except ValueError:
    print("Error: Please enter valid numeric values.")
