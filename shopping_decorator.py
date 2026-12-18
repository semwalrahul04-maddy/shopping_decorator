from functools import update_wrapper


class shoppingdeco:
    def __init__(self, func):
        self.func = func
        update_wrapper(self, func)
        self.customers = {}
        self.total_orders = 0
        self.total_revenue = 0

    def __call__(self, name, amount):
        if name not in self.customers:
            self.customers[name] = {
                "count": 0,
                "total": 0
            }

        self.customers[name]["count"] += 1
        self.customers[name]["total"] += amount
        self.total_orders += 1
        self.total_revenue += amount

        print("Customer:", name)
        print("Order:", self.customers[name]["count"])
        print("Customer Total:", self.customers[name]["total"])

        return self.func(name, amount)

    def statistics(self):
        if self.total_orders > 0:
            average = self.total_revenue / self.total_orders
        else:
            average = 0

        print("\n-- SHOPPING STATISTICS --")
        print("Total Orders:", self.total_orders)
        print("Total Revenue:", self.total_revenue)
        print("Average Order Value:", average)


@shoppingdeco
def shopping(name, amount):
    print(name, "Shopping", amount)


if __name__ == "__main__":
    shopping("Laxmi", 1000)
    shopping("Gauri", 1000)
    shopping("Laxmi", 2000)
    shopping("Gauri", 500)
    shopping.statistics()
