import random #rastgele bir sayı belirler
sayi=random.randint(1,100) #belirtilen iki sayı arasından rastgele bir sayı seçer
#print(sayi)
i=0
puan=110
while 3==3: #while'ın sonsuz döngü olması için yanına ne olursa olsun doğru olan şeyler yazılır
    tahmin=int(input("sayiyi tahmin et"))
    i+=1
    puan-=10
    if tahmin > sayi:
        print("sayıyı küçült")
    elif tahmin < sayi:
        print("sayıyı büyüt")
    else:
        print("afferim çocuk adam")
        print(i,"denemede buldunuz")
        print(f"puanınız {puan}")