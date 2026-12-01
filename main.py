"""
CS 1430 Assignment 2: The Cost of College

All of your Python for this assignment goes in this file.
The student guide explains what to build. Run check.py to test your work.
"""

# ---- CONSTANTS: do not change ----
SEMESTERS_PER_YEAR = 2
MONTHS_PER_YEAR = 9
CLASS_DAYS_PER_SEMESTER = 75
CS1430_CREDITS = 3
CS1430_MEETINGS_PER_SEMESTER = 45


# ---- FUNCTIONS: replace each return 0 ----

def cost_per_semester(annual_cost):
    """Give back what one semester costs."""
    return annual_cost / SEMESTERS_PER_YEAR


def cost_per_month(annual_cost):
    """Give back what one month of the academic year costs."""
    return annual_cost / MONTHS_PER_YEAR


def cost_per_day(annual_cost):
    """Give back what one class day costs."""
    return annual_cost / (SEMESTERS_PER_YEAR * CLASS_DAYS_PER_SEMESTER)


def cost_per_credit(annual_cost, credits):
    """Give back what one credit costs. credits is the number taken this semester."""
    return annual_cost / (SEMESTERS_PER_YEAR * credits)


def cost_per_class(annual_cost, credits):
    """Give back what one 50-minute CS 1430 class meeting costs."""
    return cost_per_credit(annual_cost, credits) * CS1430_CREDITS / CS1430_MEETINGS_PER_SEMESTER


# ---- PROGRAM ----

def main():
    annual_cost = float(input("Enter the total cost for one year: "))
    credits = int(input("Enter the credits this semester: "))

    while True:
        print("\nCost of College")
        print("1. Cost per semester")
        print("2. Cost per month")
        print("3. Cost per class day")
        print("4. Cost per credit")
        print("5. Cost per CS 1430 class period")
        print("6. Worth It?")
        print("Q. Quit")

        choice = input("Choose an option: ")

        if choice == "Q":
            break
        if choice.upper() == "Q":
            break
        elif choice == "1":
            print("Cost per semester: ${:.2f}".format(cost_per_semester(annual_cost)))
        elif choice == "2":
            print("Cost per month: ${:.2f}".format(cost_per_month(annual_cost)))
        elif choice == "3":
            print("Cost per class day: ${:.2f}".format(cost_per_day(annual_cost)))
        elif choice == "4":
            print("Cost per credit: ${:.2f}".format(cost_per_credit(annual_cost, credits)))
        elif choice == "5":
            print("Cost per CS 1430 class period: ${:.2f}".format(cost_per_class(annual_cost, credits)))
        elif choice == "6":
            hourly_wage = float(input("Enter the hourly wage you expect after graduation: "))
            hours = annual_cost / hourly_wage
            print("Worth It? You would need to work {:.1f} hours to earn back one year of college.".format(hours))
        else:
            print("Please choose 1 through 6 or Q.")


# ---- LAUNCH: do not change ----
if __name__ == "__main__":
    main()
