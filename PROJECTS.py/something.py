# Class for ONE day's expense
class ExpenseDay:
    def __init__(self, food, travel, utilities, entertainment):
        self.food = food
        self.travel = travel
        self.utilities = utilities
        self.entertainment = entertainment

    def total_expense(self):
        return self.food + self.travel + self.utilities + self.entertainment


# Class to MANAGE multiple days
class ExpenseManager:
    def __init__(self):
        self.days = []   # list of ExpenseDay objects

    def add_day(self, expense_day):
        self.days.append(expense_day)

    def total_all_days(self):
        total = 0
        for day in self.days:
            total += day.total_expense()
        return total

    def highest_spending_day(self):
        max_amount = 0
        day_number = 0

        for i in range(len(self.days)):
            if self.days[i].total_expense() > max_amount:
                max_amount = self.days[i].total_expense()
                day_number = i + 1

        return day_number, max_amount


# -------- MAIN PROGRAM --------

manager = ExpenseManager()

for i in range(1, 5):
    print(f"\nEnter details for Day {i}")
    food = int(input("Food expense: "))
    travel = int(input("Travel expense: "))
    utilities = int(input("Utilities expense: "))
    entertainment = int(input("Entertainment expense: "))

    day = ExpenseDay(food, travel, utilities, entertainment)
    manager.add_day(day)

    print(f"Total expense for Day {i}: ₹{day.total_expense():.2f}")

print("\nTotal expense for 4 days: ₹", manager.total_all_days())

day_no, amount = manager.highest_spending_day()
print(f"You spent the most on Day {day_no} (₹{amount:.2f})")