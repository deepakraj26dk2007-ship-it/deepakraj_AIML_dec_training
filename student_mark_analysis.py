marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)
print("List :", marks_list)
print("Tuple:", marks_tuple)
print("Type of marks_list :", type(marks_list))
print("Type of marks_tuple:", type(marks_tuple))
Highest and lowest marks using built-in functions
print("Highest mark:", max(marks_list))
print("Lowest mark :", min(marks_list))
Count students who scored at least 40
passed = (marks_list[0] >= 40) + (marks_list[1] >= 40) + (marks_list[2] >= 40) + (marks_list[3] >= 40) + (marks_list[4] >= 40)
print("Students who scored at least 40:", passed)
all_valid = (0 <= min(marks_list)) and (max(marks_list) <= 100)
print("All marks between 0 and 100:", all_valid)
marks_list[1] = 45
print("List after change:", marks_list)
try:
    marks_tuple[1] = 45
except TypeError as error:
    print("Tuple change failed:", error)

