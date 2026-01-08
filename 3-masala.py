import os
os.system("cls")

number = ['S001', 'S002', 'S003', 'S004']
ismlar = ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
hisob = [85, 98, 89, 92]

nested_dict = [
    {number[i]: {ismlar[i]: hisob[i]}}
    for i in range(len(number))
]

print(nested_dict)
