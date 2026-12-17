student_ids = {101,102,103,101,104,102,105}

print(student_ids)  # Output: {101, 102, 103, 104, 105}

student_ids.add(106)
print(student_ids)  # Output: {101, 102, 103, 104, 105, 106}

student_ids.remove(102)
print(student_ids)  # Output: {101, 103, 104, 105

if student_ids == 103:
    print("Student ID 103 is present in the set.")
else:
    print("Student ID 103 is not present in the set.")

print("Unique student IDs:",len(student_ids))  # Output: Unique student IDs: 5