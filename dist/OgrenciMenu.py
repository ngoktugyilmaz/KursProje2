
from pathlib import Path


STUDENT_DATA_DIR = Path(__file__).resolve().parent / "GirisB" / "OgrenciB"


def Odevler():
    print("100 soru çözülecek")
    input("Devam etmek için Enter'a basın...")


def OgretmenN():
    print("Daha çok çalışmalı")


def GirisB():
    ad = input("Öğrencinizin adını ve soyadını tekrar giriniz: ").strip()
    if not ad or Path(ad).name != ad:
        print("Geçersiz öğrenci adı.")
        return

    dosya_yolu = STUDENT_DATA_DIR / ad
    try:
        bilgiler = dosya_yolu.read_text(encoding="utf-8").strip().split("\t")
    except FileNotFoundError:
        print("Öğrenci kaydı bulunamadı.")
        return

    if len(bilgiler) != 2 or not all(bilgiler):
        print("Öğrenci kayıt dosyasının biçimi hatalı.")
        return

    print("OGRENCİ BİLGİLERİ")
    print("Kullanıcı Adı\tŞifre")
    print("═════════════════════")
    print(f"{bilgiler[0]}\t********")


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
    secim = input("Seçim? ").strip().lower()
    islemler = {
        "1": Odevler,
        "ödevler": Odevler,
        "2": OgretmenN,
        "öğretmen notu": OgretmenN,
        "3": GirisB,
        "giriş bilgileri": GirisB,
    }

    islem = islemler.get(secim)
    if islem is None:
        print("Geçersiz yazım")
        return
    islem()