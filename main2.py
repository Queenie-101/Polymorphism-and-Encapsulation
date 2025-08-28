class Computer:
    def __init__(self):
        self.__maxprice=900 #Maximum price is private
    def sell(self):
        print(f"Selling Price:{self.__maxprice}")
    def setMaxPrice(self,price):
        self.__maxprice=price
#Create the object to execute the class
C=Computer()
#Change the maxprice
C.__maxprice=1000
C.sell() #Display the maixmum price
#Create a setter 
C.setMaxPrice(1000)
C.sell()