#simple_calculator
while True:
  operator = input("what do you wanna do?\n 1) addition \n 2) subtraction \n 3) multiplication \n 4) division \n")


  print("\n good choice sir\n")

  num1 = float(input("Enter first number "))
  num2 = float(input("Enter second number "))


  if operator in ("1", "addition"):
    print("your answer is \n" , num1 + num2)

  elif  operator in ("2", "subtraction"):
    print("your answer is \n" , num1 - num2)

  elif operator in ("3", "multiplication"):
     print("your answer is \n" , num1 * num2)

  elif  operator in ("4", "division"):
    print("your answer is \n" , num1 / num2)


  end_request = input("would you like to continue sir?")

  if end_request == "no":
      print("thank you for your time")

      break
