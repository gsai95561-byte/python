from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


PYTHON = r"C:\Users\hi\OneDrive\Desktop\PYTHON"
ROOT = Path(PYTHON) / "PythonActivity-Based-Learning"

cases = [
    ("Case_55_Tuple_Transaction_Audit", "Tuple-Based Transaction Audit"),
    ("Case_56_Student_Group_Formation", "Student Group Formation with Score Balancing"),
    ("Case_57_Smart_Canteen_Management", "Smart Canteen Order and Stock Management"),
    ("Case_58_Library_Fine_Reconciliation", "Library Borrowing and Fine Reconciliation"),
    ("Case_59_Campus_Transport_Allocation", "Campus Transport Allocation"),
    ("Case_60_Manufacturing_Quality_Control", "Manufacturing Quality Control Matrix"),
    ("Case_61_Examination_Seating_Validation", "Nested List Examination Seating Validation"),
    ("Case_62_Water_Distribution_Analysis", "Water Distribution Fairness Analysis"),
    ("Case_63_Price_Fluctuation_Analysis", "Multi-Product Price Fluctuation Analysis"),
    ("Case_64_Course_Registration_Validation", "Tuple-Based Course Registration Validation"),
]

codes = {}

codes[0] = r'''# Tuple-Based Transaction Audit

def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value <= 0:
            print("Error: Enter a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Tuple-Based Transaction Audit ===")
    while True:
        count = read_positive_int("Enter number of transactions: ")
        if count is not None:
            break

    transactions = []
    for i in range(count):
        transaction_id = input("Transaction ID: ").strip()
        while not transaction_id:
            print("Error: Transaction ID cannot be empty.")
            transaction_id = input("Transaction ID: ").strip()

        transaction_type = input("Type (deposit/withdraw): ").strip().lower()
        while transaction_type not in ("deposit", "withdraw"):
            print("Error: Type must be deposit or withdraw.")
            transaction_type = input("Type (deposit/withdraw): ").strip().lower()

        while True:
            try:
                amount = float(input("Amount: "))
                if amount <= 0:
                    print("Error: Amount must be positive.")
                else:
                    break
            except ValueError:
                print("Error: Enter a valid number.")

        transactions.append((transaction_id, transaction_type, amount))

    while True:
        try:
            opening = float(input("Enter opening balance: "))
            if opening >= 0:
                break
            print("Error: Opening balance cannot be negative.")
        except ValueError:
            print("Error: Enter a valid number.")
    balance = opening
    deposits = withdrawals = 0.0
    suspicious = []

    print("\nTransaction Audit")
    print("-" * 60)
    for transaction_id, transaction_type, amount in transactions:
        if transaction_type == "deposit":
            balance += amount
            deposits += amount
            status = "VALID"
        elif amount <= balance:
            balance -= amount
            withdrawals += amount
            status = "VALID"
        else:
            status = "REJECTED - INSUFFICIENT BALANCE"
        print(f"{transaction_id}: {transaction_type}, Amount={amount:.2f}, Status={status}")
        if amount >= 50000:
            suspicious.append((transaction_id, amount))

    print("-" * 60)
    print(f"Total Deposits: {deposits:.2f}")
    print(f"Total Withdrawals: {withdrawals:.2f}")
    print(f"Final Balance: {balance:.2f}")
    print("Suspicious Transactions (amount >= 50000):")
    if suspicious:
        for item in suspicious:
            print(f"  {item[0]} - {item[1]:.2f}")
    else:
        print("  None")


if __name__ == "__main__":
    main()
'''

codes[1] = r'''# Student Group Formation with Score Balancing

def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value <= 0:
            print("Error: Enter a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Student Group Formation ===")
    while True:
        student_count = read_positive_int("Enter number of students: ")
        if student_count is not None:
            break
    while True:
        group_count = read_positive_int("Enter number of groups: ")
        if group_count is not None:
            break

    students = []
    for i in range(student_count):
        name = input(f"Student {i + 1} name: ").strip()
        while not name:
            print("Error: Name cannot be empty.")
            name = input(f"Student {i + 1} name: ").strip()
        while True:
            try:
                score = float(input(f"Score of {name}: "))
                if 0 <= score <= 100:
                    break
                print("Error: Score must be from 0 to 100.")
            except ValueError:
                print("Error: Enter a valid number.")
        students.append((name, score))

    groups = [[] for _ in range(group_count)]
    sorted_students = sorted(students, key=lambda item: item[1], reverse=True)
    for index, student in enumerate(sorted_students):
        groups[index % group_count].append(student)

    print("\nBalanced Student Groups")
    print("-" * 50)
    for i, group in enumerate(groups, start=1):
        names = ", ".join(name for name, score in group)
        total = sum(score for name, score in group)
        print(f"Group {i}: {names if names else 'Empty'}")
        print(f"  Members: {len(group)}, Average Score: {total / len(group) if group else 0:.2f}")


if __name__ == "__main__":
    main()
'''

codes[2] = r'''# Smart Canteen Order and Stock Management

def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value <= 0:
            print("Error: Enter a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Smart Canteen Management ===")
    while True:
        item_count = read_positive_int("Enter number of menu items: ")
        if item_count is not None:
            break

    inventory = {}
    for i in range(item_count):
        name = input(f"Item {i + 1} name: ").strip().lower()
        while not name:
            print("Error: Item name cannot be empty.")
            name = input(f"Item {i + 1} name: ").strip().lower()
        while True:
            try:
                price = float(input(f"Price of {name}: "))
                stock = int(input(f"Stock of {name}: "))
                if price < 0 or stock < 0:
                    print("Error: Price and stock cannot be negative.")
                else:
                    break
            except ValueError:
                print("Error: Enter a valid number.")
        inventory[name] = [price, stock]

    while True:
        order_count = read_positive_int("Enter number of order lines: ")
        if order_count is not None:
            break

    total_bill = 0.0
    print("\nOrder Processing")
    for i in range(order_count):
        name = input(f"Item name for order {i + 1}: ").strip().lower()
        if name not in inventory:
            print(f"Rejected: {name} is not on the menu.")
            continue
        try:
            quantity = int(input("Quantity: "))
            if quantity <= 0:
                print("Rejected: Quantity must be positive.")
            elif inventory[name][1] < quantity:
                print(f"Rejected: Only {inventory[name][1]} units available.")
            else:
                cost = inventory[name][0] * quantity
                inventory[name][1] -= quantity
                total_bill += cost
                print(f"Accepted: {quantity} x {name} = {cost:.2f}")
        except ValueError:
            print("Rejected: Quantity must be an integer.")

    print("\nFinal Stock")
    for name, details in inventory.items():
        print(f"{name}: Stock={details[1]}, Price={details[0]:.2f}")
    print(f"Total Bill: {total_bill:.2f}")


if __name__ == "__main__":
    main()
'''

codes[3] = r'''# Library Borrowing and Fine Reconciliation

FINE_PER_DAY = 5.0


def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value < 0:
            print("Error: Enter zero or a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Library Fine Reconciliation ===")
    while True:
        count = read_positive_int("Enter number of borrowing records: ")
        if count is not None:
            break

    records = []
    for i in range(count):
        student = input(f"Student {i + 1} name: ").strip()
        book = input("Book title: ").strip()
        while True:
            overdue = read_positive_int("Overdue days: ")
            if overdue is not None:
                break
        returned = input("Returned? (yes/no): ").strip().lower()
        while returned not in ("yes", "no"):
            print("Error: Enter yes or no.")
            returned = input("Returned? (yes/no): ").strip().lower()
        records.append((student, book, overdue, returned))

    total_fine = 0.0
    print("\nFine Reconciliation")
    print("-" * 65)
    for student, book, overdue, returned in records:
        fine = overdue * FINE_PER_DAY if returned == "yes" else overdue * FINE_PER_DAY + 50
        status = "FINE ON TIME" if returned == "yes" else "UNRETURNED PENALTY"
        total_fine += fine
        print(f"{student} | {book} | Overdue={overdue} | {status} | Fine={fine:.2f}")
    print("-" * 65)
    print(f"Total Fine to Collect: {total_fine:.2f}")


if __name__ == "__main__":
    main()
'''

codes[4] = r'''# Campus Transport Allocation

def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value <= 0:
            print("Error: Enter a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Campus Transport Allocation ===")
    routes = {}
    while True:
        route_count = read_positive_int("Enter number of routes: ")
        if route_count is not None:
            break

    for i in range(route_count):
        route_name = input(f"Route {i + 1} name: ").strip()
        while True:
            capacity = read_positive_int("Vehicle capacity: ")
            if capacity is not None:
                break
        routes[route_name] = {"capacity": capacity, "allocated": 0}

    while True:
        request_count = read_positive_int("Enter number of passenger requests: ")
        if request_count is not None:
            break

    print("\nAllocation Results")
    for i in range(request_count):
        student = input(f"Passenger {i + 1} name: ").strip()
        route = input("Route name: ").strip()
        while True:
            passengers = read_positive_int("Passengers to allocate: ")
            if passengers is not None:
                break
        if route not in routes:
            print(f"Rejected: Route {route} does not exist.")
            continue
        available = routes[route]["capacity"] - routes[route]["allocated"]
        if passengers <= available:
            routes[route]["allocated"] += passengers
            print(f"Allocated: {student}, {passengers} seat(s) on {route}")
        else:
            print(f"Rejected: {student}; only {available} seat(s) available on {route}")

    print("\nRoute Summary")
    for route, data in routes.items():
        print(f"{route}: Allocated={data['allocated']}, Capacity={data['capacity']}, "
              f"Available={data['capacity'] - data['allocated']}")


if __name__ == "__main__":
    main()
'''

codes[5] = r'''# Manufacturing Quality Control Matrix

def main():
    print("=== Manufacturing Quality Control Matrix ===")
    while True:
        try:
            rows = int(input("Enter number of production rows: "))
            columns = int(input("Enter number of columns: "))
            if rows > 0 and columns > 0:
                break
            print("Error: Rows and columns must be positive.")
        except ValueError:
            print("Error: Enter valid integers.")

    matrix = []
    defective = 0
    acceptable = 0
    for r in range(rows):
        row = []
        for c in range(columns):
            while True:
                try:
                    value = float(input(f"Quality reading [{r + 1}][{c + 1}] (0-100): "))
                    if 0 <= value <= 100:
                        break
                    print("Error: Reading must be from 0 to 100.")
                except ValueError:
                    print("Error: Enter a valid number.")
            row.append(value)
            if 80 <= value <= 100:
                acceptable += 1
            else:
                defective += 1
        matrix.append(row)

    print("\nQuality Matrix")
    for row in matrix:
        print("  ".join(f"{value:6.2f}" for value in row))
    print(f"Acceptable Readings: {acceptable}")
    print(f"Defective Readings: {defective}")
    print(f"Defect Percentage: {(defective / (rows * columns)) * 100:.2f}%")


if __name__ == "__main__":
    main()
'''

codes[6] = r'''# Nested List Examination Seating Validation

def main():
    print("=== Examination Seating Validation ===")
    while True:
        try:
            rows = int(input("Enter number of rows: "))
            columns = int(input("Enter number of columns: "))
            if rows > 0 and columns > 0:
                break
            print("Error: Rows and columns must be positive.")
        except ValueError:
            print("Error: Enter valid integers.")

    seating = []
    for r in range(rows):
        row = []
        print(f"Row {r + 1}: enter {columns} seat values separated by spaces (- for empty).")
        while True:
            values = input("> ").strip().split()
            if len(values) == columns:
                break
            print(f"Error: Enter exactly {columns} values.")
        row.extend(values)
        seating.append(row)

    seen = set()
    duplicates = []
    empty_count = 0
    for r in range(rows):
        for c in range(columns):
            seat = seating[r][c]
            if seat == "-":
                empty_count += 1
            elif seat in seen:
                duplicates.append((seat, r + 1, c + 1))
            else:
                seen.add(seat)

    print("\nSeating Matrix")
    for row in seating:
        print(" ".join(row))
    print(f"Occupied Seats: {rows * columns - empty_count}")
    print(f"Empty Seats: {empty_count}")
    if duplicates:
        print("Duplicate Seats:")
        for student, row, column in duplicates:
            print(f"  {student} at [{row}, {column}]")
    else:
        print("Duplicates: None")


if __name__ == "__main__":
    main()
'''

codes[7] = r'''# Water Distribution Fairness Analysis

def main():
    print("=== Water Distribution Fairness Analysis ===")
    while True:
        try:
            house_count = int(input("Enter number of houses: "))
            if house_count > 0:
                break
            print("Error: Enter a positive integer.")
        except ValueError:
            print("Error: Enter a valid integer.")

    allocations = []
    for i in range(house_count):
        while True:
            try:
                liters = float(input(f"Water allocation for house {i + 1} (liters): "))
                if liters >= 0:
                    break
                print("Error: Allocation cannot be negative.")
            except ValueError:
                print("Error: Enter a valid number.")
        allocations.append(liters)

    total = sum(allocations)
    average = total / house_count
    maximum = max(allocations)
    minimum = min(allocations)
    spread = maximum - minimum

    print("\nWater Distribution Report")
    for i, liters in enumerate(allocations, start=1):
        difference = liters - average
        status = "ABOVE" if difference > 0 else "BELOW" if difference < 0 else "AT"
        print(f"House {i}: {liters:.2f} L | {status} average by {abs(difference):.2f} L")
    print(f"Total: {total:.2f} L")
    print(f"Average: {average:.2f} L")
    print(f"Maximum: {maximum:.2f} L")
    print(f"Minimum: {minimum:.2f} L")
    print(f"Fairness Spread: {spread:.2f} L")
    print("Result: FAIR" if spread <= average * 0.20 else "Result: UNFAIR - review allocation")


if __name__ == "__main__":
    main()
'''

codes[8] = r'''# Multi-Product Price Fluctuation Analysis

def main():
    print("=== Multi-Product Price Fluctuation Analysis ===")
    while True:
        try:
            product_count = int(input("Enter number of products: "))
            if product_count > 0:
                break
            print("Error: Enter a positive integer.")
        except ValueError:
            print("Error: Enter a valid integer.")

    products = []
    for i in range(product_count):
        name = input(f"Product {i + 1} name: ").strip()
        price_list = []
        for month in ("January", "February", "March"):
            while True:
                try:
                    price = float(input(f"{month} price for {name}: "))
                    if price >= 0:
                        break
                    print("Error: Price cannot be negative.")
                except ValueError:
                    print("Error: Enter a valid number.")
            price_list.append(price)
        products.append((name, price_list))

    print("\nPrice Fluctuation Report")
    print("-" * 80)
    for name, prices in products:
        print(f"{name}: Jan={prices[0]:.2f}, Feb={prices[1]:.2f}, Mar={prices[2]:.2f}")
        for month_index in range(1, 3):
            previous = prices[month_index - 1]
            if previous == 0:
                print("  Change: Not applicable (previous price is zero)")
                continue
            change = ((prices[month_index] - previous) / previous) * 100
            trend = "INCREASE" if change > 0 else "DECREASE" if change < 0 else "UNCHANGED"
            month_name = "February" if month_index == 1 else "March"
            print(f"  {month_name}: {change:+.2f}% ({trend})")
        highest = max(prices)
        lowest = min(prices)
        print(f"  Highest={highest:.2f}, Lowest={lowest:.2f}, Range={highest - lowest:.2f}")
    print("-" * 80)


if __name__ == "__main__":
    main()
'''

codes[9] = r'''# Tuple-Based Course Registration Validation

def read_positive_int(prompt):
    try:
        value = int(input(prompt))
        if value < 0:
            print("Error: Enter zero or a positive integer.")
            return None
        return value
    except ValueError:
        print("Error: Invalid integer.")
        return None


def main():
    print("=== Course Registration Validation ===")
    while True:
        count = read_positive_int("Enter number of offered courses: ")
        if count is not None:
            break

    courses = {}
    for i in range(count):
        code = input(f"Course {i + 1} code: ").strip().upper()
        while not code:
            print("Error: Course code cannot be empty.")
            code = input(f"Course {i + 1} code: ").strip().upper()
        while True:
            seats = read_positive_int("Available seats: ")
            if seats is not None:
                break
        prerequisite_text = input("Prerequisites (comma-separated, or none): ").strip()
        if prerequisite_text.lower() == "none" or prerequisite_text == "":
            prerequisites = ()
        else:
            prerequisites = tuple(item.strip().upper() for item in prerequisite_text.split(","))
        courses[code] = (seats, prerequisites)

    completed_text = input("Completed courses (comma-separated, or none): ").strip()
    if completed_text.lower() == "none" or completed_text == "":
        completed = set()
    else:
        completed = set(item.strip().upper() for item in completed_text.split(","))

    while True:
        request_count = read_positive_int("Enter number of course requests: ")
        if request_count is not None:
            break

    print("\nRegistration Results")
    for i in range(request_count):
        code = input(f"Requested course {i + 1}: ").strip().upper()
        if code not in courses:
            print(f"Rejected: {code} is not offered.")
            continue
        seats, prerequisites = courses[code]
        missing = [item for item in prerequisites if item not in completed]
        if missing:
            print(f"Rejected: {code}; missing prerequisites: {', '.join(missing)}")
        elif seats <= 0:
            print(f"Rejected: {code}; no seats available.")
        else:
            courses[code] = (seats - 1, prerequisites)
            completed.add(code)
            print(f"Registered: {code}; remaining seats={seats - 1}")

    print("\nFinal Seat Availability")
    for code, details in courses.items():
        print(f"{code}: {details[0]} seat(s)")
'''

objectives = [
    "Audit tuple-based financial transactions and validate insufficient balances.",
    "Form balanced groups from student scores using a repeatable distribution algorithm.",
    "Process canteen orders safely and update inventory.",
    "Calculate library fines and identify unreturned books.",
    "Allocate limited campus transport seats without exceeding capacity.",
    "Analyze a nested quality-reading matrix and calculate defect statistics.",
    "Validate nested-list seating arrangements for duplicates and empty seats.",
    "Measure water distribution fairness using average and spread.",
    "Analyze percentage price changes across multiple products and months.",
    "Validate course registrations using offered courses, seats, and prerequisites.",
]

assumptions = [
    "Each transaction is represented as a tuple; deposits increase the balance and withdrawals decrease it.",
    "Scores are in the range 0 to 100. Student names are unique.",
    "Menu item names are unique and stocks and prices are non-negative.",
    "The fine is Rs.5 per overdue day and unreturned books add a fixed Rs.50 penalty.",
    "Each route has a fixed vehicle capacity and passenger requests consume seats.",
    "Readings from 80 to 100 are acceptable; readings below 80 are defective.",
    "A value of '-' denotes an empty seat; other values are student or roll numbers.",
    "Allocations are non-negative liters. Fairness means the spread is at most 20% of the average.",
    "Three monthly prices are collected for each product.",
    "Course codes are unique, prerequisites are already-completed course codes, and seats cannot become negative.",
]

test_scenarios = [
    [
        ("Count=1, deposit Rs.1000, opening 500", "Final balance is Rs.1500"),
        ("Count=1, withdrawal Rs.100, opening Rs.500", "Final balance is Rs.400"),
        ("Count=1, withdrawal Rs.600, opening Rs.500", "Withdrawal is rejected; balance remains Rs.500"),
        ("Amount=Rs.50000", "Transaction is marked suspicious"),
        ("Count=-2 or type='refund'", "Meaningful validation error is shown"),
    ],
    [
        ("1 student, 1 group, score=75", "One group with average 75"),
        ("4 students, 2 groups", "Each group receives two students"),
        ("Scores=100,100,0,0", "High and low scores are balanced across groups"),
        ("Group count=0", "Program prints positive-integer validation error"),
        ("Score=-10 or score=101", "Program rejects out-of-range score"),
    ],
    [
        ("Tea stock 10, order 3", "Bill Rs. price x 3 and stock becomes 7"),
        ("Tea stock 2, order 3", "Order is rejected; stock remains 2"),
        ("Unknown item", "Rejected as not on the menu"),
        ("Quantity=-1", "Quantity validation error"),
        ("Quantity='abc'", "Integer validation error"),
    ],
    [
        ("1 record, 3 overdue, returned=yes", "Fine is Rs.15"),
        ("1 record, 2 overdue, returned=no", "Fine is Rs.60"),
        ("Overdue=0, returned=yes", "Fine is Rs.0"),
        ("Overdue=-1", "Negative-input validation error"),
        ("Returned='maybe'", "Program requests yes or no"),
    ],
    [
        ("One route capacity 10, request 6", "6 seats allocated; 4 remain"),
        ("Capacity 5, request 7", "Request rejected; 5 seats remain available"),
        ("Unknown route", "Route-not-found rejection"),
        ("Passengers=0", "Positive-integer validation error"),
        ("Passengers='abc'", "Integer validation error"),
    ],
    [
        ("1x1 reading=90", "Acceptable=1, defective=0"),
        ("1x1 reading=79", "Acceptable=0, defective=1"),
        ("2x2 readings=100,90,70,80", "Acceptable=3, defective=1"),
        ("Reading=-1 or 101", "Out-of-range validation error"),
        ("Rows=0", "Positive-dimension validation error"),
    ],
    [
        ("1x3: A B -", "Occupied=2, empty=1"),
        ("2x2: A B / B C", "Duplicate B is detected"),
        ("1x1: -", "Occupied=0, empty=1"),
        ("Expected 3 values, entered 2", "Program requests exactly 3 values"),
        ("Rows=0", "Positive-dimension validation error"),
    ],
    [
        ("Four allocations: 100,100,100,100", "Spread=0; result FAIR"),
        ("100,80,120", "Average=100; spread=40"),
        ("All allocations=0", "Average=0; spread=0; result FAIR"),
        ("Allocation=-5", "Negative-value validation error"),
        ("House count='abc'", "Integer validation error"),
    ],
    [
        ("Jan=100, Feb=110, Mar=121", "February +10%, March +10%"),
        ("Jan=100, Feb=80, Mar=70", "February -20%, March -12.50%"),
        ("Jan=0, Feb=50, Mar=75", "Zero-base change is marked not applicable"),
        ("Price=-10", "Negative-price validation error"),
        ("Product count=0", "Positive-integer validation error"),
    ],
    [
        ("One offered course with 1 seat and no prerequisite", "Course is registered"),
        ("Seat count=0", "Course is rejected due to no seats"),
        ("Missing prerequisite", "Course is rejected and missing course is named"),
        ("Unknown course", "Course-not-offered rejection"),
        ("Negative seat count", "Positive-or-zero seat validation error"),
    ],
]

pseudocodes = [
"""START
Read opening balance and number of transactions
Repeat for each transaction:
  Read ID, type, and amount
  Validate type and amount
  Process deposit or reject withdrawal
  Record suspicious amount
Display totals and final balance
END""",
"""START
Read student names, scores, and group count
Sort students by score in descending order
Create groups
Assign students in round-robin order
Calculate each group size and average
Display groups
END""",
"""START
Read menu items, prices, and stocks
Read order lines
For each order:
  Check whether item exists
  Check stock and quantity
  Update stock and total bill if valid
Display final stock and bill
END""",
"""START
Read borrowing records
For each record:
  Calculate overdue fine
  Add penalty if the book is unreturned
Accumulate total fine
Display reconciliation
END""",
"""START
Read routes and capacities
Read passenger requests
For each request:
  Check route
  Check available seats
  Allocate or reject
Display route summary
END""",
"""START
Read matrix dimensions
Read all quality readings
Count acceptable and defective readings
Calculate defect percentage
Display matrix and totals
END""",
"""START
Read nested seating matrix
Scan every seat
Track seen student identifiers and duplicates
Count empty seats
Display matrix and validation report
END""",
"""START
Read house allocations
Calculate total and average
Find maximum, minimum, and spread
Mark each house as above, below, or at average
Display fairness result
END""",
"""START
Read each product and three monthly prices
For each product:
  Calculate February and March percentage changes
  Find highest, lowest, and range
Display report
END""",
"""START
Read offered courses, seats, and prerequisites
Read completed courses
Read registration requests
For each request:
  Check course exists
  Check prerequisites
  Check seats
  Register and update seats if valid
Display final availability
END"""
]

for i, (folder, title) in enumerate(cases):
    case_dir = ROOT / folder
    case_dir.mkdir(parents=True, exist_ok=True)
    (case_dir / "Output_Screenshots").mkdir(parents=True, exist_ok=True)

    (case_dir / "Problem_Statement.md").write_text(
        f"# {title}\n\n## Problem Statement\n"
        f"This case study is a beginner-friendly Python application for {title.lower()}. "
        "It demonstrates how a real organizational process can be represented through variables, "
        "collections, loops, conditions, functions, validation, and calculations.\n\n"
        "## Real-World Application\n"
        f"The program models a practical {title.lower()} workflow so that users can enter data, "
        "detect invalid situations, and obtain accurate summaries in a terminal interface.\n\n"
        "## Objectives\n"
        f"- {objectives[i]}\n"
        "- Apply validation and meaningful error handling.\n"
        "- Produce accurate formatted terminal output.\n",
        encoding="utf-8"
    )
    (case_dir / "Algorithm.md").write_text(
        f"# Algorithm: {title}\n\n"
        "1. Start the program and display a title.\n"
        "2. Read the required number of records or dimensions.\n"
        "3. Validate each numeric and text input.\n"
        "4. Store valid data using lists, tuples, dictionaries, or nested lists as appropriate.\n"
        "5. Apply the case-specific rules in loops and conditional statements.\n"
        "6. Update totals, balances, stock, seats, or status fields when the result is valid.\n"
        "7. Reject invalid operations and display meaningful error messages.\n"
        "8. Calculate the final summary and formatted percentage or difference values.\n"
        "9. Display the final result.\n"
        "10. End the program.\n",
        encoding="utf-8"
    )
    (case_dir / "Pseudocode.md").write_text(
        f"# Pseudocode: {title}\n\n```text\n{pseudocodes[i]}\n```\n",
        encoding="utf-8"
    )
    (case_dir / "main.py").write_text(codes[i], encoding="utf-8")

    test_rows = ["| No. | Input Situation | Expected Outcome | Type |",
                 "|---|---|---|---|"]
    test_types = ["Normal", "Boundary", "Boundary", "Invalid", "Invalid"]
    for number, ((situation, outcome), test_type) in enumerate(
        zip(test_scenarios[i], test_types), start=1
    ):
        test_rows.append(f"| {number} | {situation} | {outcome} | {test_type} |")
    (case_dir / "Test_Cases.md").write_text(
        f"# Test Cases: {title}\n\n" + "\n".join(test_rows) + "\n",
        encoding="utf-8"
    )
    (case_dir / "Conclusion.md").write_text(
        f"# Conclusion: {title}\n\n"
        f"The {title} program demonstrates a complete interactive data-processing workflow. "
        "It uses functions, input/output, validation, loops, conditional statements, calculations, "
        "and appropriate list, tuple, nested-list, or dictionary structures. "
        "The program converts a real-world case into a reliable terminal application while "
        "displaying clear errors and concise summaries.\n",
        encoding="utf-8"
    )
    (case_dir / "Assumptions.md").write_text(
        f"# Assumptions: {title}\n\n- {assumptions[i]}\n"
        "- Numeric input is expected to contain no currency symbols or units.\n"
        "- Text inputs can contain spaces, but leading and trailing spaces are removed.\n"
        "- The program is run in a standard Python 3 terminal/IDLE environment.\n",
        encoding="utf-8"
    )

    # Generate a simple but readable PNG flowchart.
    width, height = 900, 720
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype("arial.ttf", 18)
        small = ImageFont.truetype("arial.ttf", 15)
    except Exception:
        font = ImageFont.load_default()
        small = font

    nodes = [
        ("Start", "oval", 390, 20),
        ("Input and validate data", "rectangle", 350, 95),
        ("Store data in suitable structures", "rectangle", 330, 170),
        ("Process records and apply rules", "rectangle", 330, 245),
        ("Valid operation?", "diamond", 355, 320),
        ("Update totals or status", "rectangle", 350, 420),
        ("Display summary / reject invalid data", "rectangle", 280, 510),
        ("End", "oval", 400, 615),
    ]
    centers = {}
    for label, shape, x, y in nodes:
        if shape == "oval":
            box = (x, y, x + 120, y + 55)
            draw.ellipse(box, fill="#dff0d8", outline="black", width=2)
        elif shape == "rectangle":
            box = (x, y, x + (240 if x < 320 else 200), y + 55)
            draw.rectangle(box, fill="#ddebf7", outline="black", width=2)
        else:
            box = (x, y, x + 190, y + 80)
            draw.polygon([(x + 95, y), (x + 190, y + 40), (x + 95, y + 80), (x, y + 40)],
                         fill="#fff2cc", outline="black")
        cx = (box[0] + box[2]) // 2
        cy = (box[1] + box[3]) // 2
        bbox = draw.textbbox((0, 0), label, font=small)
        draw.text((cx - (bbox[2] - bbox[0]) // 2, cy - (bbox[3] - bbox[1]) // 2),
                  label, fill="black", font=small)
        centers[label] = (cx, box[1], cx, box[3])

    pairs = [
        ("Start", "Input and validate data"),
        ("Input and validate data", "Store data in suitable structures"),
        ("Store data in suitable structures", "Process records and apply rules"),
        ("Process records and apply rules", "Valid operation?"),
        ("Valid operation?", "Update totals or status"),
        ("Update totals or status", "Display summary / reject invalid data"),
        ("Display summary / reject invalid data", "End"),
    ]
    for start, end in pairs:
        sx, _, _, sybottom = centers[start]
        ex, eytop, _, _ = centers[end]
        draw.line((sx, sybottom, ex, eytop), fill="black", width=2)
        draw.polygon([(ex, eytop), (ex - 5, eytop - 10), (ex + 5, eytop - 10)], fill="black")

    # No branch loop is shown; "No" returns to processing.
    dx, dytop, _, dybottom = centers["Valid operation?"]
    ux, uytop, _, _ = centers["Update totals or status"]
    draw.text((580, 385), "Yes", fill="black", font=small)
    draw.line((545, 360, 620, 360), fill="black", width=2)
    draw.line((620, 360, 620, 535), fill="black", width=2)
    draw.text((10, 360), "No: print rejection", fill="black", font=small)

    image.save(case_dir / "Flowchart.png")
    (case_dir / "Output_Screenshots" / "capture_instructions.txt").write_text(
        "Capture a screenshot of a successful terminal run:\n"
        "1. Python IDLE: Open main.py, press F5, enter test data, and use Windows Snipping Tool.\n"
        "2. VS Code: Open main.py in the integrated terminal, run 'python main.py', "
        "enter test data, and use Windows Snipping Tool.\n"
        "Save the image inside this Output_Screenshots folder as sample_output.png.\n",
        encoding="utf-8"
    )

readme = """# Python Activity-Based Learning - 10 Case Studies

## Overview
This repository contains ten complete, beginner-friendly Python case studies for B.Tech first-year students.
Each case is interactive, validates input, uses core Python concepts, and is stored in a separate folder.

## Objectives
- Apply Python lists, tuples, nested lists, loops, conditions, functions, and basic calculations.
- Solve practical campus, business, and industrial data-processing problems.
- Develop readable code with meaningful variable names and comments.
- Practice test-case design, algorithm writing, pseudocode, and flowcharts.

## Technologies Used
- Python 3
- Standard Python library
- Python IDLE or Visual Studio Code
- Windows Snipping Tool or VS Code screenshots

## Repository Structure
`Case_55...Case_64` folders follow the same academic format:

- `Problem_Statement.md`
- `Assumptions.md`
- `Algorithm.md`
- `Flowchart.png`
- `Pseudocode.md`
- `main.py`
- `Test_Cases.md`
- `Output_Screenshots/`
- `Conclusion.md`

## How to Execute
1. Install Python 3 and add it to your system PATH.
2. Open a terminal in `PythonActivity-Based-Learning`.
3. Run any case:

```powershell
cd Case_55_Tuple_Transaction_Audit
python main.py
```

Repeat the `cd` command for the required case. In VS Code, open `main.py` and run it using the integrated terminal.

## Case Index
1. Case_55 - Tuple-Based Transaction Audit
2. Case_56 - Student Group Formation with Score Balancing
3. Case_57 - Smart Canteen Order and Stock Management
4. Case_58 - Library Borrowing and Fine Reconciliation
5. Case_59 - Campus Transport Allocation
6. Case_60 - Manufacturing Quality Control Matrix
7. Case_61 - Nested List Examination Seating Validation
8. Case_62 - Water Distribution Fairness Analysis
9. Case_63 - Multi-Product Price Fluctuation Analysis
10. Case_64 - Tuple-Based Course Registration Validation

## Screenshot Instructions
- Run the program and enter valid sample data.
- Capture the complete terminal output with Windows Snipping Tool.
- Save it inside that case's `Output_Screenshots` folder.
- Add the image name to the case documentation if your submission requires visible screenshots.

## Academic Integrity
This project is a guided assignment template. Students should run, understand, modify, and test every program before submission.
"""
(ROOT / "README.md").write_text(readme, encoding="utf-8")

print(f"Generated {len(cases)} case studies in {ROOT}")
