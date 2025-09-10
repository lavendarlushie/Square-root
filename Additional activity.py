days = int(input("Enter the number of days : "))

year = days // 365
week = (days % 365) // 7
day = (days % 365) % 7

print("The count of Years : ", year)
print("\nThe count of Weeks : ", week)
print("\nThe count of Days  : ", day)
