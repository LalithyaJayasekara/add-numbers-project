while True:
    
    marks_input = input("Enter your marks (0 - 100): ")

   
    if not marks_input.replace('.', '', 1).isdigit():
        print("Invalid input. Please enter a number.")
        continue

  
    marks = float(marks_input)

    
    if marks < 0 or marks > 100:
        print("Marks should be between 0 and 100.")
        continue

    
    if 75 <= marks <= 100:
        grade = "A"
    elif 65 <= marks <= 74:
        grade = "B"
    elif 55 <= marks <= 64:
        grade = "C"
    elif 35 <= marks <= 54:
        grade = "S"
    else:
        grade = "F"

    # Print the result
    print(f"Your grade is: {grade}")
   
