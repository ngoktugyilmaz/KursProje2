import os,adminKontrol,OgrenciMenu
def GirisMenu():
    while True:
        
        print("╔══════════════════════╗")
        print("║      GİRİŞ MENU      ║")
        print("╠══════════════════════╣")
        print("║                      ║")
        print("║  1-Veli              ║")
        print("║  2-Yönetici          ║")
        print("║  3-Çıkış             ║")
        print("║                      ║")
        print("╚══════════════════════╝")
        girmeyolu=input("Ne olarak gireceksiniz?(Yönetici/Veli)")
        girmeyolu=girmeyolu.lower()
        print(girmeyolu)
"""
        if girmeyolu=="çıkış":
            break

        if girmeyolu=="veli":
            girmesayisi=input("1-Giriş yap(ilk girişinizse veya şifre unutulduysa önce şifre alın)\n2-Şifre al\n").lower()

            if girmesayisi=="giriş yap" or "1":
                girilenVusername=input("Velisi olduğunuz çocuğun adını ve soyadını girin: ")
                girilenVpassword=input("Şifre girin: ")

                try:
                    OgrenciDosyaAdi=open(f"GirisB/OgrenciB/{girilenVusername}","r",encoding="utf8")
                    okunanODosya=OgrenciDosyaAdi.readlines()

                    for i in okunanODosya:
                        ayrilmisODosya=i.strip()
                        ogrenciDSonH=ayrilmisODosya.split("\t")

                    if girilenVusername in ogrenciDSonH and girilenVpassword in ogrenciDSonH:
                        OgrenciMenu()

                    else:
                        print("Giriş Başarısız")
                        continue
                        
                    

                except FileNotFoundError:
                    print("Dosya bulunamadı")
                    continue

            if girmesayisi=="şifre al" or "2":
                Vusername=input("Velisi olduğunuz çocuğun adını ve soyadını girin: ")
                VusernameD=f"GirisB/OgrenciB/{Vusername}"
                if os.path.isfile(VusernameD):
                    Vpassword=input("Şifre belirleyin: ")
                    GenelListe=open(f"GirisB/Ogrenciler Liste","a",encoding="utf8")
                    VeliDosya=open(f"GirisB/OgrenciB/{Vusername}","w",encoding="utf8")
                    GenelListe.write(f"{Vusername}")
                    VeliDosya.write(f"{Vusername}\t{Vpassword}")
                else:
                    print("Böyle bir kayıt yok") 
                    continue
                
            

                    


        if girmeyolu == "yönetici":
            girmesayisi = input("İlk girişiniz mi?(evet/hayır)").lower()

            if girmesayisi == "evet":
                Yusername = input("Kullanıcı adı belirleyin: ")
                Ypassword = input("Şifre belirleyin: ")
                YoneticiDosya = open("GirisB/YöneticiGirisB","w",encoding="utf8")
                YoneticiDosya.write(f"{Yusername}\t{Ypassword}")
                print("İşleminiz başarıyla gerçekleştirildi")
                continue

            if girmesayisi == "hayır":
                YoneticiDosya = open("GirisB/YöneticiGirisB","r",encoding="utf8")
                okunanYDosya = YoneticiDosya.readlines()

                for i in okunanYDosya:
                    ayrilmisYDosya = i.strip()
                    yoneticiDSonH = ayrilmisYDosya.split("\t")
                print("İstenilen bilgileri giriniz")
                girilenYusername = input("Kullanıcı Adı: ")
                girilenYpasword = input("Şifre: ")

                if girilenYusername in yoneticiDSonH and girilenYpasword in yoneticiDSonH:
                    print("Sisteme başarıyla giriş yapıldı.")
                    print("1-Öğrenci Sil")
                    print("2-Öğrenci Ekle")
                    print("3-Öğrencileri Liste")
                    yazi=input("Seçimiz? ")
                    if yazi == "1" :
                        adminKontrol.ogrenciSil()
                    elif yazi == "2" :
                        adminKontrol.ogrenciEkle()
                    elif yazi == "3" :
                        adminKontrol.ogrenciListele()   
                else:
                    print("Giriş Başarısız")
                    continue
"""                
GirisMenu()            
            