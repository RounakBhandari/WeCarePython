def updateProductFile(products):
        """
        Updates the productDetails.txt file with the latest product data.

        Parameters:
                products (dict): A dictionary containing updated product information with product IDs as keys. Each value should include:
                    - products[key][0] (str): Product name
                    - products[key][1] (str): Brand of the product
                    - products[key][2] (str): Quantity in stock
                    - products[key][3] (str): Cost price
                    - products[key][4] (str): Origin Country
        """
        file = open("productDetails.txt", "w")
        for key in products:
            eachItem = products[key]
            file.write(eachItem[0] + "," + eachItem[1] + "," + eachItem[2] + "," + eachItem[3] + "," + eachItem[4] + "\n")
        file.close()

        
def fileReceiptGenerator(id_,name,lines,userType):
        """
        Saves the receipt details into a text file named with the user's name and ID.

        Parameters:
            id_ (str): The randomly generated user ID.
            name (str): The name of the user (vendor or customer).
            lines (list): A list of strings representing each line of the receipt.
            userType (str): The type of user. It can be either "vendor" or "customer".
        """
        fileName = userType+"Receipt_"+name +"_" + id_
        file = open(fileName,"w")
        for line in lines:
            file.write(line)
        file.close()
            
