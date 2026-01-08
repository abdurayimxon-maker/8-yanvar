import os
os.system("cls")

login = {
	"jeymsBond" : "agent007",
	"tony_stark": "ironman101",
 	"piterParker": "spider.12.12",
	"sherlok": "sher.l04"
	}

username =  input("Username kiriting: ")
password =  input("passwordni kiriting: ")

for l, p in login.items():
    if l == username:
        if p == password:
            print("Togri parol va login")
            break
else:
    print("xatolik")