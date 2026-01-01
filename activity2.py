money = int(input("Enter how much money you have: "))

note100 = money//100
note50 = (money%100) //50
note10 = ((money%100)%50) //10

print("Note of $100: ", note100)
print("Note of $50: ", note50)
print("Note of $10: ", note10)
