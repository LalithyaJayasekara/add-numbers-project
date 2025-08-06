
while True:
   
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    
    total = num1 + num2

    
    print("The sum is:", total)

  
    again = input("Do you want to add more numbers? (yes/no): ").strip().lower()

   
    if again == "no":
        print("Program ended.")
        break
