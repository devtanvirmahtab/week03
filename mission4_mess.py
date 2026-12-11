members = {
    "Rafi": {"meals": 0, "deposit": 0},
    "Niloy": {"meals": 0, "deposit": 0},
    "Sakib": {"meals": 0, "deposit": 0},
}

bazar = [
    ("1 Dec", "Rafi", 2400), 
    ("8 Dec", "Niloy", 2100), 
    ("15 Dec", "Sakib", 1950), 
    ("22 Dec", "Rafi", 1290)
]


def add_meal(name, meal):
    members[name]["meals"] = meal
    
def add_deposit(name,amount): 
    members[name]["deposit"] = amount
    
def add_bazar(date, name, amount): 
    bazar.append((date, name, amount))

def meal_rate(): 
    total_bazar_amount  = 0
    for x in bazar:
        total_bazar_amount += x[-1]
    


# def report():