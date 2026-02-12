list_sellingPrice =[0] #Declaring a list with element '0' in 0th index

def readFromFile():
    """
    Reads product details from the 'productDetails.txt' file and stores them in a dictionary.
    It also calculates and stores the selling price (2 times the cost price) for each product in a list.

    Returns:
    dict: A dictionary with product ID as the key (starting from 1) and the product details as the value.
          Each value is a list with 5 elements in the following order:
              Product Name (str): Name of the product
              Brand (str): Brand of the product
              Quantity (str): Quantity available in stock
              Cost Price (str): Buying price of one item (used to calculate selling price)
              Origin Country (str): The country where the product was made

    """
#Reading data from productDetails.txt file
    dict_productDetails = {} #Declaring an empty dictionary

    list_cart = []
    detailFile = open("productDetails.txt",'r')
    productDetails  = detailFile.read() 
    detailFile.close()
    list_productDetails = productDetails.split('\n') #Adding each line from the file to a list
    for i in range(1, len(list_productDetails)):
        dict_productDetails[i] = list_productDetails[i-1].split(',') #Adding id(1,2,..) as keys and list items as value in the dictionary
    for value in dict_productDetails.values():
        list_sellingPrice.append(int(value[3])*2) #storing selling price to another list since sp = 2*cp
    return dict_productDetails
    
