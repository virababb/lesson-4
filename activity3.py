print("Enter what marks you got for 4 different subjects: ")
maths = int(input("Maths: "))
english = int(input("English: "))
science = int(input("Science: "))
hindi = int(input("Hindi: "))

sum = maths + english + science + hindi

perc = (sum/400)*100

print("Percentage is: ", perc)