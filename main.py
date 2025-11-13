def Addition(num1 ,num2):
    return num1+num2

def Subtraction(num1 ,num2):
    return(num1 -num2)

def Multiplication(num1 ,num2):
    return(num1*num2)

def Division(num1 , num2):
    if num2==0:
        return("Errorrrrr!!!! DividedByZero!!!")

    return(num1/num2)

def main():

    # Arrays(lists) for oerations and their names
    operations =[Addition , Subtraction , Multiplication , Division]
    operation_names =["Addition ", "Subtraction ", "Multiplication" , "Division"]
    #Array to store the history
    history=[]

    while True:
        print("\n-----SIMPLE CALCULATOR-----")

        num1= int(input("Enter a first number: "))
        num2=int(input("Enter a second number: "))

        print("\n Select Operations : ")
        #enumerate to loop through the list with index
        for i , name in enumerate(operation_names ,start=1):
            print(f"{i}.{name}")

        print("5. View History")
        print("6. Exit")
   
        choice=int(input("Enter your choice: "))
        if 1<=choice<=4:
            result = operations[choice - 1](num1, num2)
            print(f"\nResult of {operation_names[choice - 1]} = {result}")
            # Store in a history

            record=f"{num1} {operation_names[choice -1 ]} {num2} ={result}"
            history.append(record)

        elif choice==5:
            print("\n----CALCULATION HISTORY----")
            if not history:
                print("No calculations yet...")
            else:
              for i, record in enumerate(history, start=1):
                print(f"{i}. {record}")
        elif choice==6:
            print("Existing Calculator.......")
            break
        else:
          print("Invalid choice! Try Again.")
main()