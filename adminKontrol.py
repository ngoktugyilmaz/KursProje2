import os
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
    
def ogrenciListele():
    d=open("GirisB/Ogrenciler Liste","r",encoding="utf8")
    OgrenciLis=d.readlines()
    print("Öğrenciler Liste")
    print("═══════════════════════════")

    for kayit in OgrenciLis:
        temizk = kayit.strip() 
        parcalis = temizk.split(";")
        print(parcalis[0])
 