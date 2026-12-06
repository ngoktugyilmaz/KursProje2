import os
def adminMenu():
    print("╔══════════════════════╗")
    print("║      ADMİN MENU      ║")
    print("╠══════════════════════╣")
    print("║                      ║")
    print("║  1-Öğrenci Sil       ║")
    print("║  2-Öğrenci Ekle      ║")
    print("║  3-Öğrenci Listele   ║")
    print("║                      ║")
    print("╚══════════════════════╝")
    Secim=input("Seçiminiz?")
    if Secim=="1"or Secim=="2"or Secim=="3":
        Secim=Secim
    else:
        Secim=Secim.lower()    
    if Secim=="1"or Secim=="öğrenci sil":
        ogrenciSil()
    elif Secim=="2"or Secim=="öğrenci ekle":
        ogrenciEkle()
    elif Secim=="3"or Secim=="öğrenci listele":
        ogrenciListele()
def ogrenciSil():
    while True:
        silinecekOgrenciAd=input("Silinecek öğrencinin adını girin(Çıkmak için 'Çıkış' yazın): ")
        #dosya=open(f"GirisB/OgrenciB/{silinecekOgrenciAd}","w")
        if silinecekOgrenciAd=="Çıkış":
            return
        SilinecekD=f"GirisB/OgrenciB/{silinecekOgrenciAd}"
        if os.path.isfile(SilinecekD):
            teyit=input("Emin misiniz?(Evet/Hayır)".lower())

            if teyit=="evet":
                os.remove(SilinecekD)
                print("Dosya başarıyla silindi")
            if teyit=="hayır":
                continue
        else:
            print("Dosya bulunamadı")
            
def ogrenciEkle():
    kayitEdilecekOgrenci=input("Ad ve soyad giriniz: ") 
    OgrenciD=open(f"GirisB/OgrenciB/{kayitEdilecekOgrenci}","w",encoding="utf8")
    GenelListe=open(f"GirisB/Ogrenciler Liste","a",encoding="utf8")
    GenelListe.write(f"{kayitEdilecekOgrenci}\n")
    
def ogrenciListele():
    d=open("GirisB/Ogrenciler Liste","r",encoding="utf8")
    OgrenciLis=d.readlines()
    print("Öğrenciler Liste")
    print("═══════════════════════════")

    for kayit in OgrenciLis:
        temizk = kayit.strip() 
        parcalis = temizk.split("\t")
        print(parcalis[0])

 