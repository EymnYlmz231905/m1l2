import random
harfler="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
uzunluk=int(input("şifremizin uzunluğu kaç olsun?"))
sifre=""
for i in range(uzunluk):
    sifre+=random.choice(harfler)
print(sifre)