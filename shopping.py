product1= input("Enter the name of the first product: ")
price1= float(input("Enter the price of the first product: "))


product2= input("Enter the name of the second product: ")
price2= float(input("Enter the price of the second product: "))


product3= input("Enter the name of the third product: ")
price3= float(input("Enter the price of the third product: "))


total= price1 + price2 + price3
average= total / 3


total_rounded= round(total, 2)
average_rounded= round(average, 2)

# Format to two decimal places and replace dot with comma for Rand format
total_str= "{:.2f}".format(total_rounded).replace(".", ",")
average_str= "{:.2f}".format(average_rounded).replace(".", ",")

print("The Total of", product1 + ",", product2 + ",", product3,
      "is R" + total_str + " and the average price of the items is R" + average_str + ".")