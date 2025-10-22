import random
operatorler=["+","-","*","%","/","**","//"]

operator=random.sample(operatorler,3)



soru=str(random.randint(1,10)),operator[1],str(random.randint(1,10)),str(random.randint(1,10))
print(soru)
ayirici=""
soru=ayirici.join(soru)


"""
sorular=["55/5+10""45*3"]
sayi=random.randint(0,2)
print(sorular[sayi])"""

sonuc=(eval(soru))
print(sonuc)
cevap=input("cevabı giriniz")

if cevap==sonuc:
    print("tebrikler doğru cevap")
else:
    print("yanlış cevap")
