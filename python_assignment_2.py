# Python Assignment 2: List, Dictionary, Set & Conditional Statements

# ---------- LIST ----------
print("----- LIST -----")

# 1. Creation
age_list = [24, 25, 26, 27, 28]
name_list = ["Anu", "Bala", "Charan", "Divya", "Elango"]
print("age_list:", age_list)
print("name_list:", name_list)

# 2. Operations / Modifications
name_list.append("Yazhini")
print("After append:", name_list)

age_list.insert(2, 30)
print("After insert:", age_list)

name_list.remove("Yazhini")
print("After remove:", name_list)

popped_age = age_list.pop()
print("Popped element:", popped_age, "| age_list:", age_list)

age_list.extend([29, 30, 26])
print("After extend:", age_list)

age_list.sort(reverse=True)
print("Sorted (descending):", age_list)

print("Max age:", max(age_list))
print("Min age:", min(age_list))
print("Sum of ages:", sum(age_list))

# 3. Accessing elements
print("First element:", name_list[0])
print("Last element:", name_list[-1])
print("Index 2 to 4:", name_list[2:5])   # the end index 5 is excluded
print("Reverse order:", name_list[::-1])

# ---------- DICTIONARY ----------
print("\n----- DICTIONARY -----")

student_marks = {"Arun": 75, "Bhavya": 88, "Karthik": 69, "Meena": 92, "Ravi": 57}
print("student_marks:", student_marks)

print("Meena's mark:", student_marks["Meena"])

student_marks["Janani"] = 80
print("After adding Janani:", student_marks)

student_marks["Ravi"] = 82
print("After updating Ravi:", student_marks)

print("Keys:", list(student_marks.keys()))
print("Values:", list(student_marks.values()))
print("Items:", list(student_marks.items()))

# ---------- SET ----------
print("\n----- SET -----")

my_set = set(['a', 'e', 'i', 'o', 'u', 'a', 'a', 'i'])
print("my_set:", my_set)
# Explanation: a set stores only unique values, so the repeated 'a' and 'i'
# are removed. A set is also unordered, so the printed order may differ
# from the input order and can change between runs.

try:
    my_set[4] = 's'
except TypeError as error:
    print("Error:", error)
# Explanation: sets are unordered and have no index positions, so an element
# cannot be changed using my_set[4]. To modify a set, use add(), remove()
# or discard().

set1 = {1, 3, 5, 7, 9}
set2 = {2, 3, 5, 8, 10}
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))

# ---------- CONDITIONAL STATEMENTS ----------
print("\n----- PERFORMANCE CATEGORY -----")

try:
    score = float(input("Enter your score (0 to 10): "))

    if not 0 <= score <= 10:
        print("Invalid score. Please enter a value from 0 to 10.")
    elif score > 7:
        print("Above Average: Excellent work! Keep it up.")
    elif score >= 4:
        print("Average: Good effort! Keep practicing, there's room for improvement.")
    else:
        print("Below Average: Need to improve your performance, consistent practice will lead to better results.")
except ValueError:
    print("Invalid input. Please enter a number.")
