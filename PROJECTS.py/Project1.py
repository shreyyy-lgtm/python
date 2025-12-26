class SmartExpenseTracker:

    def __init__(self,food,travel,utilities,entertainment):
        self.food = food
        self.travel = travel
        self.utilities = utilities
        self.entertainment = entertainment
    
    def total_expense(self):
         return self.food + self.travel + self.utilities + self.entertainment

    def everydaytotal(self,day1,day2,day3,day4):
        return day1 + day2 + day3 + day4
    

    
print("Enter details for Day 1:")
day1=SmartExpenseTracker(int(input("Enter food expense: ")),int(input("Enter travel expense: ")),int(input("Enter utilities expense: ")),int(input("Enter entertainment expense: ")))
print("Your  Day1 total expense is : " ,day1.total_expense())

print("Enter details for Day 2:")
day2=SmartExpenseTracker(int(input("Enter food expense: ")),int(input("Enter travel expense: ")),int(input("Enter utilities expense: ")),int(input("Enter entertainment expense: ")))
print("Your Day2 total expense is : " ,day2.total_expense())

print("Enter details for Day 3:")
day3=SmartExpenseTracker(int(input("Enter food expense: ")),int(input("Enter travel expense: ")),int(input("Enter utilities expense: ")),int(input("Enter entertainment expense: ")))
print("Your  Day3 total expense is : " ,day3.total_expense())
print("Enter details for Day 4:")
day4=SmartExpenseTracker(int(input("Enter food expense: ")),int(input("Enter travel expense: ")),int(input("Enter utilities expense: ")),int(input("Enter entertainment expense: ")))
print("Your Day4 total expense is : $" ,day4.total_expense())

d1=SmartExpenseTracker( day1.total_expense(), day2.total_expense(), day3.total_expense(), day4.total_expense())

print("Your total expense for 4 days is : $" ,d1.everydaytotal(day1.total_expense(), day2.total_expense(), day3.total_expense(), day4.total_expense()))

if day1.total_expense() > day2.total_expense() and day1.total_expense() > day3.total_expense() and day1.total_expense() > day4.total_expense():
    print("You spent the most on Day 1")
elif day2.total_expense() > day1.total_expense() and day2.total_expense() > day3.total_expense() and day2.total_expense() > day4.total_expense():
    print("You spent the most on Day 2")
elif day3.total_expense() > day1.total_expense() and day3.total_expense() > day2.total_expense() and day3.total_expense() > day4.total_expense():
    print("You spent the most on Day 3")
elif day1.total_expense() == day2.total_expense() and day1.total_expense() == day3.total_expense() and day1.total_expense() == day4.total_expense():
    print("You spent the same on all days")
    
else:
    print("You spent the most on Day 4")




 


# print("Your total expense is : " ,d1.total_expense())
# d1.percentage()
# print(d1.percentage())
 