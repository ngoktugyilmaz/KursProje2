def OgrenciMenu():
    """""
    print("Giriş başarılı")
    print("╔══════════════════════╗")
    print("║      VELİ MENU       ║")
    print("╠══════════════════════╣")
    print("║                      ║")
    print("║  1-Ödevler           ║")
    print("║  2-Öğretmen Notu     ║")
    print("║  3-Şifre Bilgisi     ║")
    print("║                      ║")
    print("╚══════════════════════╝")
    answer=input("Seçim? ")
    if answer=="ödevler" or "1":
        OgrenciMenu.Odevler()
    """
    print("başarılı")