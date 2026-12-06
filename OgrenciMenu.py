
def Odevler():
     print("100 soru çözülecek")

     input()
def OgretmenN():
    print("Daha çok çalışmalı")

def GirisB():
    ad=input("Öğrencinizin adını ve soyadını tekrar giriniz: ")
    d=open(f"GirisB/OgrenciB/{ad}","r",encoding="utf8")
    OkunanD=d.readlines()
    for i in OkunanD:
        OgrenciBilgiDSonH=[]
        AyrilmisD=i.strip()
        OgrenciBilgiDSonH=AyrilmisD.split("\t")

    
    print("OGRENCİ BİLGİLERİ")
    print("Kullanıcı Adı\tŞifre")
    print("═════════════════════")
    print(f"{OgrenciBilgiDSonH[0]}\t{OgrenciBilgiDSonH[1]}")

def Menu():
   
    print("╔══════════════════════╗")
    print("║      VELİ MENU       ║")
    print("╠══════════════════════╣")
    print("║                      ║")
    print("║  1-Ödevler           ║")
    print("║  2-Öğretmen Notu     ║")
    print("║  3-Giriş Bilgileri   ║")
    print("║                      ║")
    print("╚══════════════════════╝")
    answer=input("Seçim? ")
    if answer=="1"or answer=="2"or answer=="3":
        answer=answer
        
    else:
        answer=answer.lower()

    if answer=="ödevler" or answer=="1":
        Odevler()

    elif answer=="öğretmen notu"or answer=="2":
        OgretmenN()   

    elif answer=="giriş bilgileri"or answer=="3":
        GirisB()
    else:
        print("Geçersiz yazım")