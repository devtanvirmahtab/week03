khata = {}

def add_due(khata,name, amount):
    if amount <=0:
        return 'The amount must be greater than 0.'
    if name in khata:
        khata[name] += amount
    else:
        khata[name] = amount

    return khata



def pay(khata, name, amount=None):

    if name not in khata:
        return None

    if amount is None:
        amount = khata[name]

    if amount <= 0:
        return "The amount must be greater than 0."

    if amount >= khata[name]:

        change = amount - khata[name]

        del khata[name]

        return change

    else:
        khata[name] -= amount

        return 0

def total_due(khata):
    return sum(khata.values())


def top_debtor(khata):
    if not khata:
        return None

    return max(khata.items(), key=lambda item: item[1])


def report(khata):

    print("\n========== Due Book ==========")

    if not khata:
        print("No due on this book.")
        return

    for name, amount in khata.items():
        print(f"{name} : ৳{amount}")

    print("-------------------------------")
    print(f"Total due : ৳{total_due(khata)}")


def add_many(khata, *entries):

    for name, amount in entries:
        result = add_due(khata, name, amount)

        if isinstance(result, str):
            return result

    return khata


add_due(khata, "Rahim", 500)
add_due(khata, "Karim", 1200)
add_due(khata, "Sumi", 300)
add_due(khata, "Tanvir", 450)

report(khata)

print("Total due:", total_due(khata))
print("Top Debtor:", top_debtor(khata))

print("\nKarim paid:", pay(khata, "Karim", 700))

print("Sumi paid", pay(khata, "Sumi"))

print("Rahim paid:", pay(khata, "Rahim", 1000))

report(khata)

result = pay(khata, "Jamal", 100)

if result is None:
    print("There is no due in this name.")

# Negative amount
print(add_due(khata, "Rahim", -50))


# Bonus testing
add_many(
    khata,
    ("Rahim", 500),
    ("Karim", 1200),
    ("Sumi", 450)
)

report(khata)