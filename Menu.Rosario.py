#------------------ Menu Program ------------------
name = input("What is your name?  ")
section = input("What is your Section?  ")
portal = input("Do you want to learn? (YES/NO)?").strip().upper()
cap = name.title()
sec = section.title()
print(f"Name: {cap} \nSection: {sec}")

if portal == "NO":
  print("Okay, Goodbye!!")
elif portal != "YES":
  print("Please put Yes and No only. Thank you!")
while portal == "YES":
    print(" --------------------------- Menu----------------------------------")
    print("1. Printing In Python \n2. Variables In Python")
    print("3. Conditional Statement\n4. Looping Statement")
    print("5. Arrays \n6. Dictionaries \n7. Functions \n8. Exit ") 
    print(" ")
    Menu = input("Choose topic do you wanted: ")
#----------------------- Printing In Python --------------------
    
  #1
    if Menu == "1":
      
      while True:
          print("----------------------- PRINTING IN PYTHON ------------------------")
          print("1. SIMPLE PRINTING \n2. PRINTING WITH STRINGS AND CONCATENATION ")
          print("3. BACK TO MAIN MENU")
          print(" ")
          choices1 = input("Choose a number?  ")
# choices 1: Simple Printing
          if choices1 == "1":
            print(" ")
            print("-------------------- Simple Printing ----------------------\n \n")
            print("Input:")
            print('print("Apple") \nprint("Orange") \nprint("Anna") ')
            print(" ")
            print("Output: \nApple \nOrange \nAnna")
            print(" ")
            print("-------------------------------------------------------------------")
      #choices 2: Printing with strings
          elif choices1 == "2":
            print("----------- Printing with Strings-----------")
            print(" ")
            print("-------------------------------------------------------------------")
            print("#1variable\t#2 Value ")
            print('string1 \t= \t "Hello" \nstring2 \t=  \t "World!" \nstring3\t =  \t "Rosario"')
            print(" ")
            print('print(string1+" "+string2+" "+string3)')
            print("Output: \n Hello World! Rosario ")
            print(" ")
            print(" ")
            print("Printing With New Line:")
            print(" ")
            print('print("Hello") \nprint(" \\n") \n print("World!") ')
            print(" ")
            print("Output: \nHello ")
            print(" ")
            print("World!")
            print("-------------------------------------------------------------------")
          elif choices1 == "3":
            break
          else:
            print("Invalid Choice")

  #2------------------- VARIABLES IN PYTHON----------------------------------
    elif Menu == "2":
      
      while True:
          print("-------------VARIABLES IN PYTHON-----------")
          print(" ")
          print("1. MULTIPLICATION AND CONCATENATION \n OF PRINTING WITH VARIABLES ")
          print("2. EXPLANATION OF NO.1 \n3. BACK TO MAIN MENU")
          print(" ")
          choices2 = input("Choose a number:   ")
          if choices2 == "1":
            print(" ")
            print("-------------------------------------------------------------------")
            print("enter any number: 3 \nenter any number 5 \nresult: 15")
            print("-------------------------------------------------------------------")
          elif choices2 == "2":
            print(" ")
            print("-----------------------------------------------------")
            print('x = int(input("enter any number: 3 "))')
            print('y = int(input("enter any number: 5 "))')
            print("result = x * y \nprint(result) \n15")
            print("-------------------------------------------------------------------")
          elif choices2 == "3":
            break
          else:
            print("Invalid")

  #3 -----------------CONDITIONAL STATEMENT----------------------------   
    elif Menu == "3":
      
      while True:
        print("----------CONDITIONAL STATEMENT-----------")
        print("1. CONDITIONAL STATEMENT DEFINITION \n2. CONDITIONAL STATEMENT SAMPLE PROGRAM \n3. BACK TO MAIN MENU")
        print(" ")
        choices3 = input("Choose a number:   ")
        if choices3 == "1":
          print('A conditional statement (also called an \n implication or if-then statement) is a logical \nstatement that links two propositions \nin the form "If p, then q," where one \noutcome depends on a condition. ')
        elif choices3 == "2":
          print("-------------------------------------------------------------------")
          print("CONDTINAL STATEMENT EXAMPLE: \nMINOR/SENIOR")
          print(" ")
          print(" ")
          print('age = int(input("How old are you? "))')
          print(" ")
          print('if age >= 60: \n\tprint("You Are Senior, Paldo na!!")')
          print('elif age >= 18: \n\t print("You Are Adult"')
          print('elif age < 18: \n\t print("You Are Minor, bawal pa makulong!")')
          print('else:\nprint("Invalid")')
          print(" ")
          print("OUTPUT:\nage = 20\nYou Are Adult")
          print(" ")
          print("age = 17\nYou Are Minor, bawal pa makulong!")
          print(" ")
          print("age = 61\nYou are Senior")
          print(" ")
          print('age = eight\n"Invalid"')
          print("-------------------------------------------------------------------")
        elif choices3 == "3":
          break
        else:
          print("Invalid")

   #4 ------------------- LOOPING STATEMENTS ------------------------    
    elif Menu == "4":
      
      while True:
          print("-----------------LOOPING STATEMENTS-----------------")
          print("1. LOOPING DEFINITION \n2. FOR LOOP PROGRAM SAMPLE \n3.WHILE LOOP PROGRAM SAMPLE \n4.BACK TO MAIN MENU")
          print(" ")
          choices4 = input("Choose a number:  ")
          if choices4 == "1":
            print("Definition:")
            print(" ")
            print("A looping statement is a programming \nconstruct that runs a block of code \nrepeatedly until a specified condition \nis met or a collection of items is processed. ")
            print(" ")
          elif choices4 == "2":
            print("-------------------------------------------------------------------")
            print("FOR LOOP SAMPLE")
            print(" ")
            print('number = -abs(int(input("input any number")))')
            print("for x in range(25, 0, number): \n\tfor y in range(5): ")
            print('\t\tprint(x, end= " ")')
            print("\tprint()")
            print(" ")
            print("Input any Negative number you want !!")
            print(" ")
            number = -abs(int(input("input any number:  ")))
            for x in range(25, 0, number):
              for y in range(5):
                print(x, end=" ")
              print()
            print("-------------------------------------------------------------------")
          elif choices4 == "3":
            print("---------------------- WHILE LOOP ---------------------------------")
            print(" ")
            print(" WHILE LOOP SAMPLE PROGRAM: ")
            print(" ")
            print("INPUT: ")
            print(" ")
            print('islogin = True \nwhile islogin == True: \n\tusername = input("Enter your username:   ") \n\tpassword = ("Enter your password:   ") \n\tif username == "James" and password == "James123": \n\t\tprint("You are logged in") \n\t\tislogin = False \nelse: \n\tprint("Invalid username or password")')
            print(" ")
            print("OUTPUT:")
            print("-------------------------------------------------------------------")
            print(" ")
            print("Answer #1: \nusername = James \npassword = James123 \nPrint = You are logged in")
            print(" ")
            print("Answer #2: \nusername = Joshua \npassword=James \nPrint = Invalid username or password")
            print(" ")
            print("------------------------------------------------------------------")
          elif choices4 == "4":
            break
          else:
            print("Invalid")
   #5---------------------- Arrays ---------------------------------------
    elif Menu == "5":
      while True:
        print("------------------------ARRAYS--------------------------------")
        print(" ")
        print("--------------------------------------------------------------")
        print("1. DEFINITION \n2. ARRAY PROGRAM SAMPLE \n3. BACK TO MAIN MENU")
        print(" ")
        choices5 = input("Choose a number: ")
        print(" ")
        if choices5 == "1":
          print("Definition: ")
          print("array is a data structure that stores \na collection of items of the same data \ntype in contiguous memory, \naccessed by a zero-based index. ")
        elif choices5 == "2":
          print("------------------------------------------------------------")
          print("ARRAYS SAMPLE PROGRAM:")
          print(" ")                   #0        #1      #2
          print('INPUT: \nfruits = ["Apple", "Banana", "Orange"] \nfruits.append(Pinapple) \nprint(fruits[0][2] \nprint(fruits)')
          print(" ")
          print("OUTPUT:")
          print(" ")
          print("['Apple','Orange']\n ['Apple', 'Banana', 'Orange', 'Pineapple']")
          print(" ")
          print("-------------------------------------------------------------")
          print("Functions: ")
          print(" ")
          print("append() ---> Adding \ninsert() ---> Adding to Specific Number")
          print("remove() ---> Remove \npop() ---> Removing Specific Number")
          print("-------------------------------------------------------------")
        elif choices5 == "3":
          break
        else:
          print("Invalid")
          
   #6---------------------- DICTIONARIES -------------------------------------
    elif Menu == "6":
      
      while True:
          print("-----------------------DICTIONARIES--------------------------")
          print(" ")
          print("1. DICTIONARIES DEFINITION \n2. DICTIONARIES PROGRAM SAMPLE \n3. BACK TO MAIN MENU")
          print(" ")
          choices6 = input("Choose a number:  ")
          if choices6 == "1":
            print("-----------------------------------------------------------")
            print("In Python, a dictionary (dict) is a built-in data \nstructure that stores data in key:value \npairs inside curly braces {}.")
            print(" ")
            print("-----------------------------------------------------------")
          elif choices6 == "2":
            print("-----------------SAMPLE DICTIONARIES-----------------------")
            print(" ")
            print("Example #1")
            print(" ")
            print('Sung_jinwoo = ["Stealth", "Sprint Quicksilver", "Bloodlust", "Dagger Rush"]\nStealt = print("Conceals his presence and signature completely, \\n allowing him to strike without warning. \n ===") \nSolo_leveling = [Sung_jinwoo, "Cha Hae-in", "Sung Suho"] \nromances = ["overflow", "school prison", "Secret Class", "Circle"] \nactions_ = ["Lotnb", "AOT", Solo_leveling, "Pick me up"] \nhorrors = ["Another","Perfect Mlue", "Higurashi:" ] \nanime_type = {"romance": "drama", "action": actions_, "horror": "pass"} \nprint(anime_type["action"][2][0][0])')
            print(" ")
            print("OUTPUT: ")
            print(" ")
            print(" Conceals his presence and \nsignature completely, allowing \nhim to strike without warning.\n=== Stealth")
            print(" ")
            print("-----------------------------------------------------------")
          elif choices6 == "3":
            break
          else:
            print("Invalid")

   #7---------------------- FUNCTIONS ----------------------------------------         
    elif Menu == "7":
      
      while True:
          print("------------------FUNCTIONS------------------")
          print("DEFINITION: ")
          print(" ")
          print("A function in Python is a reusable,\nself-contained block of code that performs a \nspecific task and runs only when called")
          print(" ")
          print("1. PRINTING FUNCTIONS \n2. RETURN FUNCTIONS \n3. BACK TO MAIN MENU")
          print(" ")
          choices7 = input("Choose a number:   ")
          if choices7 == "1":
            print("----------------PRINTING FUNCTION---------------")
            print(" ")
            print("-------------------------------------------------------------------")
            print('#1 variable and Value\nname= "Joshua"')
            print("Funtion:")
            print(" ")
            print('print("My name is", name)')
            print("Output: \nMy name is Joshua")
          elif choices7 == "2":
            print("-----------------RETURN FUNCTIONS-----------------")
            print(" ")
            print("Example #1")
            print("INPUT:")
            print(" ")
            print("def add(a, b): \n\treturn a + b \nresult = add(5,10) \nprint(result)")
            print(" ")
            print("OUTPUT:")
            print(" ")
            print("15")
            print(" ")
            print("-------------------------------------------------")
            print("Example #2")
            print(" ")
            print("INPUT: ")
            print('def name2(name, age): \n\tmessage1 = f"Hello {name}" \n\tmessage = f"You are now {age}" \n\treturn message1 + " \\n " + message \nname4 = name2("James", "18") \nprint(name4)')
            print(" ")
            print("OUTPUT: ")
            print(" ")
            print("Hello James \nYou are now 18")
            print(" ")
            print("-------------------------------------------------------------------")
          elif choices7 == "3":
            break
          else:
            print("Invalid")    

  #8 ------------------------EXIT---------------------------------------------   
    elif Menu == "8":  
      print("Okay, Good Bye!")
      break
else:
  print("Thank You!")


  
      
      