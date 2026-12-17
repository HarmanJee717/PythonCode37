# Student tuple
card = ("Maya", 9, "B")

# TODO 1
print("Student:", card[0])
print("Grade and section:", card[1:3])

# Subject lists
monday_list = ["Art", "English", "Maths", "Science"]
tuesday_list = ["English", "History", "Maths", "Music"]

# TODO 2
monday = set(monday_list)
tuesday = set(tuesday_list)

print("Monday:", len(monday), sorted(monday))

# TODO 3
monday.discard("Art")
tuesday.add("Computing")
monday.discard("Dance")

print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))

# TODO 4
print("Both days:English, math", )
print("Either day: computing, english, history, maths, music ", )
print("Only Monday: science", )
print("Exactly one day:computing history music science",)