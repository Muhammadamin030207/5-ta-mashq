# 1. 
son = 25
for i in range(1, son + 1):
    if i * i == son:
        print("1) Kvadrat ildiz:", i)
        
# 2. 
mevalar = ["olma", "banan", "nok", "gilos"]

son = int(input(" 2) Istalgan son kiriting: "))
indeks = son % len(mevalar)

print("Tasodifiy meva:", mevalar[indeks])

# 3
year = 2025
age = int(input('3) Yoshingiz :    '))
print(year - age)

# 4. 
import os
os.mkdir("yangi_papka")
print(" 4) Yangi papka yartildi")

# 5. 
def python_versiyasi():
    versiya = "3.13.7"
    return f"Python versiyasi {versiya}"

print("5)", python_versiyasi())



