import operations
from read import readFromFile
def homePage():

    """
    Displays the main menu for the WeCare system and processes user input to perform actions such as displaying products, restocking, selling, or exiting the system.

    Parameters:
        None

    Returns:
        None

    Raises:
        ValueError: If the user enters a non-numeric value when asked to choose a menu option
    
    """
    print("#"*50,"|---Welcome To WeCare---|","#"*50)
    while True:
        try:
            print("Press : \n 1: To Display Available Products\n 2: To Restock\n 3: To Sell\n 4: Exit\n")
            buyOrSell = input("Enter your option: ")
            if (buyOrSell == "1"):
                operations.displayProducts(readFromFile())
                lastQuestion()
                break
            elif(buyOrSell == "2"):
                operations.restockProducts()
                lastQuestion()
                break
            elif (buyOrSell == "3"):
                operations.sellProducts()
                lastQuestion()
                break   
            elif (buyOrSell == "4"):
                print("Thank You for using our system. Regards : We Care")
                return
            else:
                print("Invalid Input! Try Again!")
                continue
        except ValueError:
            print("Invalid Input, Try Again.")
            continue
        

def lastQuestion():
    """
    Asks the user if they want to return to the homepage or exit the system.

    If the user enters '1', it will take them back to the homepage.
    Otherwise, it will exit the system.
    """
    
    finalDecision = input("Press 1 to go to Homepage or press any key to exit the system: ")
    if finalDecision == "1":
        homePage()
        return
    else:
        print("Thank You for using our system. Regards : We Care")
        return  
  

homePage()
