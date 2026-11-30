def GirisMenu():
    while True:
        print("GİRİŞ MENU")
        girmeyolu=input("Ne olarak gireceksiniz?(Yönetici/Veli)").lower()

        if girmeyolu=="çıkış":
            break

        if girmeyolu=="veli":
            girmesayisi=input("İlk girişiniz mi?(kaydol/giriş yap))").lower()

            if girmesayisi=="kaydol":
                Vusername=input("Velisi olduğunuz çocuğun adını ve soyadını girin: ")
                Vpassword=input("Şifre girin: ")
                Vemail=input("Email adresinizi girin: ")
                GenelListe=open(f"GirisB/Ogrenciler Liste","a",encoding="utf8")
                VeliDosya=open(f"GirisB/OgrenciB/{Vusername}","a",encoding="utf8")
                GenelListe.write(f"{Vusername}\t{Vemail}\n")
                VeliDosya.write(f"{Vusername}\t{Vpassword}\t{Vemail}")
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

                else:
                    print("Giriş Başarısız")
                    continue
                
GirisMenu()            
            