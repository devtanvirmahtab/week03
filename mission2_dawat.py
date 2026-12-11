
groom_list = [
    "Rahim Uncle",
    "Karim Uncle",
    "Sumi Aunt",
    "Jamal Brother",
    "Rahim Uncle",
    "Nasir Sir"
]


bride_list = [
    "Sumi Aunt",
    "Nasir Sir",
    "Ruby Sister",
    "Tanvir",
    "Ruby Sister"
]


friends = ["Tanvir", "Sakib", "Jamal Brother"]

hall = ("Shapla Community Center", 25)


food_price_per_plate = 350


def find_duplicates(lst):

    seen = set()
    duplicates = set()

    for name in lst:
        if name in seen:
            duplicates.add(name)
        else:
            seen.add(name)

    return duplicates



def clean(lst):

    return sorted(set(lst))



groom_set = set(clean(groom_list))
bride_set = set(clean(bride_list))


all_cards = groom_set | bride_set

total_cards = len(all_cards)


common_guests = groom_set & bride_set


only_groom = groom_set - bride_set


only_bride = bride_set - groom_set


def total_guests(cards, per_card=4):

    return cards * per_card


def total_food_cost(guests):

    return guests * food_price_per_plate


def all_guests(*lists):

    result = set()

    for lst in lists:
        result = result | set(lst)

    return result


# ==================================
# Display Results
# ==================================

print("Groom's side duplicates:", find_duplicates(groom_list))
print("Bride's side duplicates:", find_duplicates(bride_list))

print("\nClean groom's list:", clean(groom_list))
print("Clean bride's list:", clean(bride_list))

print("\nTotal cards required:", total_cards)

print("Common guests:", sorted(common_guests))
print("Only groom's side:", sorted(only_groom))
print("Only bride's side:", sorted(only_bride))


# ==================================
# Case 1: 4 guests per card
# ==================================

guests_4 = total_guests(total_cards)

print("\n--- 4 Guests Per Card ---")
print("Total guests:", guests_4)
 

# Tuple unpacking
name, capacity = hall

if guests_4 > capacity:

    extra = guests_4 - capacity

    print(f"{name}: {extra} extra guests! ⚠️")

else:

    empty = capacity - guests_4

    print(f"{empty} seats are available.")

print("Total food cost:", total_food_cost(guests_4))


# ==================================
# Case 2: 3 guests per card
# ==================================

guests_3 = total_guests(total_cards, per_card=3)

print("\n--- 3 Guests Per Card ---")
print("Total guests:", guests_3)

if guests_3 > capacity:

    extra = guests_3 - capacity

    print(f"{name}: {extra} extra guests!")

else:

    empty = capacity - guests_3

    print(f"{empty} seats are available.")

print("Total food cost:", total_food_cost(guests_3))

# ==================================
# Bonus: Combine Three Lists
# ==================================

guests = all_guests(groom_list, bride_list, friends)

print("\n--- Bonus ---")
print("All unique guests:", sorted(guests))
print("Total cards required:", len(guests))
