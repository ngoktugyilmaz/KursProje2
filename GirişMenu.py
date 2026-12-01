import os,adminKontrol
def GirisMenu():
    while True:
        print("GİRİŞ MENU")
        girmeyolu=input("Ne olarak gireceksiniz?(Yönetici/Veli)").lower()

        if girmeyolu=="çıkış":
            break

        if girmeyolu=="veli":
            girmesayisi=input("Giriş yap(ilk girişinizse veya şifre unutulduysa önce şifre alın)\nŞifre al").lower()

            if girmesayisi=="şifre al":
                Vusername=input("Velisi olduğunuz çocuğun adını ve soyadını girin: ")
                VusernameD=f"GirisB/OgrenciB/{Vusername}"
                if os.path.isfile(VusernameD):
                    Vpassword=input("Şifre belirleyin: ")
                else:
                    print("Böyle bir kayıt yok") 
               
                GenelListe=open(f"GirisB/Ogrenciler Liste","a",encoding="utf8")
                VeliDosya=open(f"GirisB/OgrenciB/{Vusername}","w",encoding="utf8")
                GenelListe.write(f"{Vusername}")
                VeliDosya.write(f"{Vusername}\t{Vpassword}")
                continue
                
            
            if girmesayisi=="giriş yap":
                girilenVusername=input("Velisi olduğunuz çocuğun adını ve soyadını girin: ")
                girilenVpassword=input("Şifre girin: ")

                try:
                    OgrenciDosyaAdi=open(f"GirisB/OgrenciB/{girilenVusername}","r",encoding="utf8")
                    okunanODosya=OgrenciDosyaAdi.readlines()

                    for i in okunanODosya:
                        ayrilmisODosya=i.strip()
                        ogrenciDSonH=ayrilmisODosya.split("\t")

                    if girilenVusername in ogrenciDSonH and girilenVpassword in ogrenciDSonH:
                        print("Giriş başarılı")

                    else:
                        print("Giriş Başarısız")
                        continue
                        
                    

                except FileNotFoundError:
                    print("Dosya bulunamadı")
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
                
GirisMenu()            
            