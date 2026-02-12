import random
import datetime
import write
import read  



def displayProducts(productDetails):
    """
    Prints the list of products with their details in a table format.

    Parameters:
        productDetails (dict) : A dictionary that stores details of all products using product IDs as keys.
        Each value in the dictionary is a list containing:
        - Product Name (str): The name of the product
        - Brand Name (str): The brand of the product
        - Available Quantity (int): Total items available in stock
        - Cost Price (str): The cost price of the product
        - Origin Country (str): The country where the product is made

    Returns:
        None

    Examples:
        >>> productDetails = {1:["Cream","Garnier","60,"200","Nepal"]}
        >>> displayProducts(productDetails)
        #This will display the product information in table format.
    """
#Displaying the product details from the dictionary
    print("\n"," "*3,"*"*47,"-- PRODUCT DETAILS --","*"*46)
    print(" "*4,"+","-"*5,"+","-"*18,"+","-"*22,"+","-"*22,"+","-"*20,"+","-"*10,"+")
    print(" "*4,"| ","ID   |\tProduct Name\t  |\tBrand Name\t   |\tOrigin Country\t    |\tAvailable Qty\t   |\tPrice\t|")
    print(" "*4,"+","-"*5,"+","-"*18,"+","-"*22,"+","-"*22,"+","-"*20,"+","-"*10,"+")

    for key,value in productDetails.items():
        print(" "*4,"|  ",key,end="   |\t")
        if key == 1:
            print(value[0],"  |\t",value[1],"\t   |\t",value[4],"\t    |\t    ",value[2],"\t   |\t",read.list_sellingPrice[key],"  |\n")
        elif key == 2:
            print(value[0],"    |\t",value[1],"\t   |\t",value[4],"\t    |\t    ",value[2],"\t   |\t",read.list_sellingPrice[key],"   |\n")
        elif key == 3:
            print(value[0],"\t  |\t",value[1],"\t   |\t",value[4],"\t\t    |\t    ",value[2],"\t   |\t",read.list_sellingPrice[key],"  |\n")
        elif key ==4:
            print(value[0],"\t  |\t",value[1],"\t   |\t",value[4],"\t\t    |\t    ",value[2],"\t   |\t",read.list_sellingPrice[key],"   |\n")
    print(" "*4,"+","-"*5,"+","-"*18,"+","-"*22,"+","-"*22,"+","-"*20,"+","-"*10,"+")




def generateRandomId(name):
    """
    Generates a random ID based on the given name by combining unique characters from the name with a random number.

    Parameters:
        name (str): The name used to generate the random ID. The function will use the unique characters of this name.

    Returns:
        str: A randomly generated ID that combines the unique characters from the name and a random number between 100 and 9999.

    Examples:
        >>> generateRandomId("Hello")
        'eHol_1025'
    """
    randomNumber = random.randint(100,9999)
    randomNameList = list(set(name))
    randomName = ""
    for i in range(len(randomNameList)):
        randomName += randomNameList[i]
    return randomName + "_" + str(randomNumber)

def restockProducts():
    """
    Allows the user to restock products by selecting an item and adding a certain quantity to the stock.
    It generates a vendor ID and updates the stock details with new quantities and prices.

    Parameters:
        None

    Returns:
        None

    Raises:
        ValueError: If the user enters an invalid product id or quantity (i.e. non-integer value)
    """
    newAddedItems = []
    totalWithoutVat = 0
    vendorName = input("Enter the vendor's name: ")
    vendorId = generateRandomId(vendorName)
    print("Your Id is : \t",vendorId)
    print("\n\nThis is the list of products in your stock")
    availableProducts = read.readFromFile()
    displayProducts(availableProducts)
    print("Select the id of the product which you want to add to the stock")
    while True:
        try:
            productId = int(input("Enter the product id: "))
            if( productId not in availableProducts):
                print("Invalid product id!! Try again \n")
                continue
            qtyToAdd = int(input("Enter the quantity you want to restock: "))
            if qtyToAdd <= 0:
                print("Quantity cannot be zero or a negatve number")
                continue
            foundInAddedItems = False
            for items in newAddedItems:
                if items[0] == productId:
                    foundInAddedItems = True
                    items[3] += qtyToAdd
                    items[5] += items[4]*qtyToAdd
                    totalWithoutVat += items[5]
            if not foundInAddedItems:
                selectedProduct = availableProducts[productId]
                price = int(selectedProduct[3])
                stockQuantity = int(selectedProduct[2])
                stockQuantity += qtyToAdd
                availableProducts[productId][2] = str(stockQuantity)
                subTotal = price * qtyToAdd
                totalWithoutVat += subTotal 
                newAddedItems.append([productId,selectedProduct[0] , selectedProduct[1], qtyToAdd, price, subTotal])

        except ValueError:
            print("Invalid product id!! Try again \n")
            continue

        if not buyMore():
            break
    restockReceiptGenerator(newAddedItems,vendorName, vendorId, totalWithoutVat)
    write.updateProductFile(availableProducts)
    
        






def restockReceiptGenerator(itemList, vendorName, vendorId, totalWithoutVat):
    """
    Generates and prints a restock receipt for the products added to the stock, including the vendor's information, product details, and VAT calculation.
    It also creates a file with receipt details.

    Parameters:
        itemList (list): A list of items being restocked, where each item is a list containing:
            - Product ID (int): The product id
            - Product Name (str): The name of the product
            - Brand Name (str): The brand of the product
            - Quantity (int): The quantity of the product being restocked
            - Price (int): The price per unit of the product
            - Total (float): The total price for the quantity added to stock
        vendorName (str): The name of the vendor
        vendorId (str): The unique ID of the vendor
        totalWithoutVat (int): The total price of the products before VAT is applied

    Returns:
        None

    Raises:
        None

    """
    vatAmt = int(totalWithoutVat * 0.13)
    totalWithVat = vatAmt + totalWithoutVat
    year= str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    transactionDate = year + "/" + month + "/" + day + " "
    transactionTime = hour + ":" + minute + ":" + second
    lines = []
    lines.append("_________________________________________________________________\n")
    lines.append("\n*-*-*-*-*-*-*-*-*-*-*-- WeCare Receipt --*-*-*-*-*-*-*-*-*-*-*\n")
    lines.append("_________________________________________________________________\n")
    lines.append("Vendor Name : " + vendorName + "\t\t\t" + "Vendor ID: " + vendorId +"\n")
    lines.append("Date: " + transactionDate +"\t\t\t\t" + "Time: " + transactionTime +"\n")
    lines.append("-----------------------------------------------------------------\n")
    lines.append("Product Name\t\tBrand\t\tQty\tPrice\tTotal\n")
    lines.append("_________________________________________________________________\n")
    for eachItem in itemList:
        if eachItem[0] == 1:
            lines.append(eachItem[1]+"        "+eachItem[2]+"\t     \t"+str(eachItem[3])+"\t "+str(eachItem[4])+"\t"+str(eachItem[5])+"\n")
        elif eachItem[0] == 2:
            lines.append(eachItem[1]+"\t       "+eachItem[2]+"\t        "+str(eachItem[3])+"\t "+str(eachItem[4])+"\t"+str(eachItem[5])+"\n")
        elif eachItem[0] == 3:
            lines.append(eachItem[1]+"\t       "+eachItem[2]+"\t"+str(eachItem[3])+"  \t "+str(eachItem[4])+"\t"+str(eachItem[5])+"\n")
        elif eachItem[0] ==4:
            lines.append(eachItem[1]+"  \t       "+eachItem[2]+"  \t"+str(eachItem[3])+"   \t"+str(eachItem[5])+"\t"+str(eachItem[5])+"\n")
    lines.append("_________________________________________________________________\n")
    lines.append("\t\t\t\t\t\tTotal :  "+ str(totalWithoutVat)+"\n")
    lines.append("\t\t\t\t      Vat Amount(13%) :  "+ str(vatAmt)+"\n")
    lines.append("-----------------------------------------------------------------\n")
    lines.append("\t\t\t\t\t  Grand Total :  "+ str(totalWithVat)+"\n")
    lines.append("_________________________________________________________________\n")

    for line in lines:
        print(line,end="")
    write.fileReceiptGenerator(vendorId,vendorName,lines,"vendor")
    





def sellProducts():
    """
    Allows the user to sell products by selecting a product, entering the quantity, and updating the available stock.
    The user also receives a receipt with the details of the products purchased, including disount amount provided.

    Parameters:
        None

    Returns:
        None

    Raises:
        ValueError: If the user enters an invalid input (i.e. a non-integer value)

    """
    sellItemsList = []
    availableProducts = read.readFromFile()
    customerName = input("Enter your Name : ")
    customerId = generateRandomId(customerName)
    print("Your Id is : ",customerId)
    while True:
        try:
            displayProducts(availableProducts)            
            productId = int(input("Enter the id of the product you want to buy : "))

            if(productId not in availableProducts):
                print("Product not available, Try Again !!")
                continue
            
            qty = int(input("Enter the Quantity: "))
            if qty <=0:
                print("Invalid input!! Quantity cannot be zero or a negative number")
                continue
            if int(availableProducts[productId][2]) < qty:
                print("Sorry, we don't have much quantity available, Try Again !")
                continue
            else:
                availableProducts[productId][2] = str(int(availableProducts[productId][2]) - qty)
                write.updateProductFile(availableProducts)
            itemInCart = False
            for items in sellItemsList:
                if items[0] == productId:
                    items[1] += qty
                    items[3] = items[1]//3 #updates free items 
                    itemInCart = True
                    
            if not itemInCart:          
                freeQty = qty//3 #Saves free items qty
                sellingPrice = read.list_sellingPrice[productId]
                productName = availableProducts[productId][0]
                productBrand = availableProducts[productId][1]
                sellItemsList.append([productId, qty, sellingPrice,freeQty,productName,productBrand])
        except ValueError:
            print("Invalid Input. Enter a valid number")
            continue

        
        if not buyMore():
            break
    
    sellReceiptGenerator(sellItemsList,customerName,customerId)
    




def sellReceiptGenerator(items,customerName,customerId):
    """
    This function creates and prints a receipt for the customer's purchase.

    Parameters:
        items (list): A list that contains details of the products bought. Each item in the list includes:
            - productId (int): The ID of the product.
            - quantity (int): How many items were bought.
            - sellingPrice (int): Price of one item.
            - freeQty (int): Number of free items given.
            - productName (str): Name of the product.
            - productBrand (str): Brand of the product.
        customerName (str): Name of the customer.
        customerId (str): Unique ID of the customer.

    Returns:
        None
    """
    year= str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    transactionDate = year + "/" + month + "/" + day + " "
    transactionTime = hour + ":" + minute + ":" + second
    
    lines = []
    lines.append("_________________________________________________________________\n")
    lines.append("\n*-*-*-*-*-*-*-*-*-*-*-- WeCare Receipt --*-*-*-*-*-*-*-*-*-*-*\n")
    lines.append("_________________________________________________________________\n")
    lines.append("Customer Name : " + customerName + "\t\t\t" + "Customer ID: " + customerId +"\n")
    lines.append("Date: " + transactionDate +"\t\t\t\t" + "Time: " + transactionTime +"\n")
    lines.append("-----------------------------------------------------------------\n")
    lines.append("Product Name\t\tBrand\t\tQty\tPrice\tTotal\n")
    lines.append("_________________________________________________________________\n")
    discountAmount = 0
    beforeDiscountTotal = 0
    for item in items:
        qty = item[1]
        sp = item[2]
        freeQty = item[3]
        total = sp * qty
        discountAmount += freeQty * sp
        beforeDiscountTotal += total
        
        if item[0] == 1:
            lines.append(item[4]+"        "+item[5]+"\t     \t"+str(item[1])+"\t "+str(item[2])+"\t"+str(total)+"\n")
        elif item[0] == 2:
            lines.append(item[4]+"\t       "+item[5]+"\t        "+str(item[1])+"\t "+str(item[2])+"\t"+str(total)+"\n")
        elif item[0] == 3:
            lines.append(item[4]+"\t       "+item[5]+"\t"+str(item[1])+"  \t "+str(item[2])+"\t"+str(total)+"\n")
        elif item[0] ==4:
            lines.append(item[4]+"  \t       "+item[5]+"  \t"+str(item[1])+"   \t"+str(item[2])+"\t"+str(total)+"\n")
    grandTotal = beforeDiscountTotal - discountAmount
    lines.append("_________________________________________________________________\n")
    lines.append("\t\t\t\t\t\tTotal :  "+ str(beforeDiscountTotal)+"\n")
    lines.append("\t\t\t\t       Discount Amount :  "+ str(discountAmount)+"\n")
    lines.append("-----------------------------------------------------------------\n")
    lines.append("\t\t\t\t\t  Grand Total :  "+ str(grandTotal)+"\n")
    lines.append("_________________________________________________________________\n")

    for line in lines:
        print(line,end="")
    write.fileReceiptGenerator(customerId,customerName,lines,"customer")
    


    
def buyMore():
    """
    Asks the user if they want to continue buying more products.

    Parameters:
        None
        
    Returns:
        bool: Returns True if the user enters 'y' (yes), False if the user enters 'n' (no).

    """
def buyMore():
    while True:
        buyMoreInput = input("Do you want to buy more? (Y/N) : ").lower()
        if(buyMoreInput == "y"):
            return True
        elif (buyMoreInput == "n"):
            return False
        else:
            print("Incorrect Input, Try Again")

    




        
                
