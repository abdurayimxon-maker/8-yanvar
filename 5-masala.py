import os
os.system("cls")


grades = {'Math': [88, 89, 90], 'Physics': [92, 94, 89], 'Chemistry': [90, 87, 93]}
change_value = 3

updated_grades = {subject: [x + change_value for x in scores] for subject, scores in grades.items()}
print(updated_grades)