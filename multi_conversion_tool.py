
#multi coversion tool
while True:

  converter = input(("\n what would you like to convert?\n") + "(1) weight\n" + "(2) height\n" + "(3) temperature\n" + ("please put input input in the form of the number\n"))


  if converter == "1":

    print("\n weight converter \n")
    
    weight = float(input("\n enter your weight"))
    unit  = input("\n kilograms or pounds? (K or L): ")

    if unit == "K":
      weight = weight * 2.205
      unit ="lbs."
      print(f"\n your weight is: {round(weight, 1)} {unit}")

    elif unit == "L":
      weight = weight / 2.205
      unit ="kgs."
      print(f"\n your weight is: {round(weight, 1)} {unit} \n")

    else:
      print("the unit is invalid")

  

  if converter == "2":

    print("\n height converter \n")
    
    height = float(input("\n enter your height"))
    unit  = input("\n centime or feet? (C or F): ")

    if unit == "C":
      height = height * .0328084
      unit ="ft."
      print(f"\n  your height is: {round(height, 2)} {unit}")

    elif unit == "F":
      height = height / 0.0328084
      unit ="cms."
      print(f"\n your height is: {round(height, 2)} {unit} \n")

    else:
      print("the unit is invalid")



      
  if converter == "3":

    print("\n tempe converter \n")
    
    temp = float(input("\n enter your temp"))
    unit  = input("\n celcius or farhenite ? (C or F): ")

    if unit == "C":
      temp = temp * 1.8 + 32
      unit ="f."
      print(f"\n  your temperature is: {round(temp, 2)} {unit}")

    elif unit == "F":
      temp = temp *  0.5556 -  32 
      unit ="c."
      print(f"\n your temperature  is: {round(temp, 2)} {unit} \n")

    else:
      print("the unit is invalid")
  



