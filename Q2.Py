marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks)
print("Marks List:", marks)
print("Data Type:", type(marks))
print("Marks Tuple:", marks_tuple)
print("Data Type:", type(marks_tuple))
Print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
count = ((marks[0] >= 40) +
         (marks[1] >= 40) +
         (marks[2] >= 40) +
         (marks[3] >= 40) +
         (marks[4] >= 40))

print("Students scored at least 40:", count)
valid = (0 <= marks[0] <= 100 and
         0 <= marks[1] <= 100 and
         0 <= marks[2] <= 100 and
         0 <= marks[3] <= 100 and
         0 <= marks[4] <= 100)

print("All marks are valid:", valid)
marks[0] = 80
print("Modified List:", marks)
try:
    marks_tuple[0] = 80
except TypeError:
    print("Tuple cannot be modified")

# List is mutable, but tuple is immutable.
