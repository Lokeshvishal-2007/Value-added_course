marks = {
    "Arun": 85,
    "Bala": 90,
    "Charan": 78,
    "Diya": 95
}

print(marks.keys())
print(marks.values())
tot = len(marks)
print("Total number of elements in the dictionary is:", tot)

highest = max(marks.values())
highest_mark = [k for k in marks.values() if k == highest]
print("student with the highest mark is:", highest_mark)

average = sum(marks.values()) / len(marks)
print(f"Average of the marks is: {average:.2f}")