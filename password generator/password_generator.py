import random
letters=["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O"
         "P","Q","R","S","T","U","V","W","X","Y","Z"]
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=["!","@","#","$","%","&","(",")","*","^"]
print("Welcome to Password Generator!!!")
L=int(input("Enter how many letters you want:"))
N=int(input("Enter how many numbers you want:"))
S=int(input("Enter how many symbols you want:"))
password_list=[]
for i in range(1,L+1):
    char=random.choice(letters)
    password_list.append(char)

for i in range(1,N+1):
    char=random.choice(numbers)
    password_list.append(char)

for i in range(1,S+1):
    char=random.choice(symbols)
    password_list.append(char)

random.shuffle(password_list)
password = ""
for char in password_list:
    password=password+char
print(password)


