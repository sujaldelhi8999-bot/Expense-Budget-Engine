class Budget:
    def __init__(self, monthly, food, travel, subs, shopping, savings):
        self.monthly = monthly
        self.food = food
        self.travel = travel
        self.subs = subs
        self.shopping = shopping
        self.savings = savings
    
        self.status = "NOT DECIDED"
        self.total = 0
        self.rem = 0
        self.bud = "NOT DECIDED"
        self.exp = "NOT DECIDED"
        self.prio = "NOT DECIDED"
        self.sav_adv = "NOT DECIDED"
        self.corr = "NOT CORRUPTED"

        # VALIDATION
        if self.monthly <= 0:
            self.status = "INVALID BUDGET"

        elif self.food < 0 or self.travel < 0 or self.subs < 0 or self.shopping < 0:
            self.status = "INVALID EXPENSE"

        elif self.savings < 0:
            self.status = "INVALID SAVINGS"

        else:
            self.status = "VALID"

        # TOTAL + REMAINING
        if self.status == "VALID":
            self.total = self.food + self.travel + self.subs + self.shopping
            self.rem = self.monthly - self.total

            # BUDGET STATUS
            if self.total > self.monthly:
                self.bud = "OVERSPENDING"

            elif self.rem >= self.savings:
                self.bud = "BUDGET SAFE"

            else:
                self.bud = "SAVINGS RISK"

            # EXPENSE CATEGORY
            if self.total <= self.monthly * 0.40:
                self.exp = "LOW SPENDING"

            elif self.total <= self.monthly * 0.70:
                self.exp = "MODERATE SPENDING"

            else:
                self.exp = "HIGH SPENDING"

            # PRIORITY WARNING
            if self.food > self.monthly * 0.40:
                self.prio = "FOOD EXPENSE HIGH"

            elif self.shopping > self.monthly * 0.30:
                self.prio = "SHOPPING EXPENSE HIGH"

            elif self.subs > self.monthly * 0.20:
                self.prio = "SUBSCRIPTION EXPENSE HIGH"

            else:
                self.prio = "SPENDING BALANCED"

            # SAVINGS ADVICE
            if self.rem < 0:
                self.sav_adv = "You are overspending. Reduce expenses immediately."

            elif self.rem < self.savings:
                self.sav_adv = "Savings goal not achieved. Cut unnecessary spending."

            else:
                self.sav_adv = "Savings goal achieved. Maintain this budget."

            # CORRUPTION CHECK
            if self.total > self.monthly and self.bud == "BUDGET SAFE":
                self.corr = "BUDGET STATE CORRUPTED"

            elif self.rem < 0 and self.sav_adv == "Savings goal achieved. Maintain this budget.":
                self.corr = "BUDGET STATE CORRUPTED"

    def __str__(self):
        return f"""Monthly Budget: {self.monthly}
Food Expense: {self.food}
Travel Expense: {self.travel}
Subscription: {self.subs}
Shopping: {self.shopping}
Savings Goal: {self.savings}
Status: {self.status}
Total Expense: {self.total}
Remaining: {self.rem}
Budget Status: {self.bud}
Expense Category: {self.exp}
Priority Warning: {self.prio}
Savings Advice: {self.sav_adv}
Corruption Status: {self.corr}"""


monthly = float(input("Enter monthly budget: "))
food = float(input("Enter food expense: "))
travel = float(input("Enter travel expense: "))
subs = float(input("Enter subscription expense: "))
shopping = float(input("Enter shopping expense: "))
savings = float(input("Enter savings goal: "))

b1 = Budget(monthly, food, travel, subs, shopping, savings)

print(b1)