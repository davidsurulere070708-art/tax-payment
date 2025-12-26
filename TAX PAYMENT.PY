# Tax Payment Calculator for 2009 US Federal Income Tax

# Define tax brackets for each filing status
# Each status has a list of (lower, upper, rate)
status_brackets = [
    # 0: Single
    [
        (0, 8350, 0.10),
        (8351, 33950, 0.15),
        (33951, 82250, 0.25),
        (82251, 171550, 0.28),
        (171551, 372950, 0.33),
        (372951, float('inf'), 0.35)
    ],
    # 1: Married Filing Jointly or Qualifying Widow(er)
    [
        (0, 16700, 0.10),
        (16701, 67900, 0.15),
        (67901, 137050, 0.25),
        (137051, 208850, 0.28),
        (208851, 372950, 0.33),
        (372951, float('inf'), 0.35)
    ],
    # 2: Married Filing Separately
    [
        (0, 8350, 0.10),
        (8351, 33950, 0.15),
        (33951, 68525, 0.25),
        (68526, 104425, 0.28),
        (104426, 186475, 0.33),
        (186476, float('inf'), 0.35)
    ],
    # 3: Head of Household
    [
        (0, 11950, 0.10),
        (11951, 45500, 0.15),
        (45501, 117450, 0.25),
        (117451, 190200, 0.28),
        (190201, 372950, 0.33),
        (372951, float('inf'), 0.35)
    ]
]

# Prompt for filing status
status = int(input("Enter filing status (0 for single, 1 for married filing jointly or qualified widow(er), 2 for married filing separately, 3 for head of household): "))

# Validate status
if status not in [0, 1, 2, 3]:
    print("Invalid filing status. Please enter 0, 1, 2, or 3.")
    exit()

# Prompt for taxable income
income = float(input("Enter taxable income: "))

# Validate income
if income < 0:
    print("Taxable income cannot be negative.")
    exit()

# Get the brackets for the status
brackets = status_brackets[status]

# Calculate tax
tax = 0.0
for lower, upper, rate in brackets:
    if income > lower:
        taxable_in_bracket = min(income, upper) - lower
        tax += taxable_in_bracket * rate
    else:
        break

# Print the result
print(f"Your tax is: ${tax:.2f}")