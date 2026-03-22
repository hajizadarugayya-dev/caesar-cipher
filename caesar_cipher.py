print("=" * 50)
print("      🔐 SEZAR ŞİFRƏLƏMƏ ALƏTİ")
print("=" * 50)

def sezar_sifrele(metn, aci):
    """Mətni Sezar üsulu ilə şifrələyir"""
    netice = ""
    for herf in metn:
        if herf.isalpha():  # Yalnız hərfləri dəyiş
            # Böyük/kiçik hərf kontrolu
            if herf.isupper():
                baslangic = ord('A')
            else:
                baslangic = ord('a')
            
            # Yeni hərfi hesabla
            yeni = (ord(herf) - baslangic + aci) % 26
            netice += chr(baslangic + yeni)
        else:
            # Rəqəm və simvollar olduğu kimi qalsın
            netice += herf
    return netice

def sezar_sifre_ac(sifreli_metn, aci):
    """Şifrələnmiş mətni açır"""
    return sezar_sifrele(sifreli_metn, -aci)

# Əsas proqram
while True:
    print("\n" + "-" * 40)
    print("1. Şifrələ")
    print("2. Şifrəni aç")
    print("3. Çıx")
    
    secim = input("\nSeçiminiz (1-3): ")
    
    if secim == "1":
        metn = input("Şifrələnəcək mətn: ")
        try:
            aci = int(input("Açar (1-25): "))
            if 1 <= aci <= 25:
                netice = sezar_sifrele(metn, aci)
                print(f"\n🔐 Şifrələnmiş mətn: {netice}")
            else:
                print("Açar 1-25 arası olmalıdır!")
        except:
            print("Xəta! Açar rəqəm olmalıdır.")
            
    elif secim == "2":
        sifreli = input("Şifrələnmiş mətn: ")
        try:
            aci = int(input("Açar (1-25): "))
            if 1 <= aci <= 25:
                netice = sezar_sifre_ac(sifreli, aci)
                print(f"\n🔓 Açılmış mətn: {netice}")
            else:
                print("Açar 1-25 arası olmalıdır!")
        except:
            print("Xəta! Açar rəqəm olmalıdır.")
            
    elif secim == "3":
        print("Proqram bağlanır. Təhlükəsiz qalın! 🔒")
        break
        
    else:
        print("Yanlış seçim! 1, 2 və ya 3 daxil edin.")