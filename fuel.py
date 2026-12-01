type=input("Enter fuel(petrol or Diesel):")
quantity=int(input("Enter quantity in litre:"))
price=int(input("Enter price per litre:"))
total = quantity*price
print("/n---purchaseDetails---")
print("Fuel type:",type)
print("Quantity:",quantity,"liters")
print("Price:",price,"Rs")
print("Total price:",total)
