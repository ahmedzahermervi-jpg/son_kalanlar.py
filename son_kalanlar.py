import random

# Oyun Dünyası ve Karakter Ayarları
oyun_adi = "Kansas City: Son Kalanlar"
karakter = {
    "aclik": 100, "susuzluk": 100, "saglik": 100,
    "envanter": ["Tabanca"], "yakit": 50, "konum": "Orman"
}

def durum_paneli():
    print(f"\n--- {oyun_adi} | Konum: {karakter['konum']} ---")
    print(f"Açlık: %{karakter['aclik']} | Susuzluk: %{karakter['susuzluk']} | Sağlık: %{karakter['saglik']}")
    print(f"Envanter: {karakter['envanter']} | Araç Yakıtı: %{karakter['yakit']}")
    print("------------------------------------------")

def aksiyon_sec():
    print("\n1. Şehir Merkezine Git (Araba ile)")
    print("2. Ormanda Su ve Yemek Ara")
    print("3. Terkedilmiş Havaalanına Git (Uçak Ara)")
    print("4. Silahını Kontrol Et")
    
    secim = input("Ne yapmak istersin? ")
    
    # İhtiyaçların zamanla azalması
    karakter["aclik"] -= 10
    karakter["susuzluk"] -= 15
    
    if secim == "1":
        karakter["konum"] = "Kansas City Merkezi"
        karakter["yakit"] -= 20
        print("Şehre vardın. Her yer yıkılmış, sokaklarda çeteler var!")
    elif secim == "2":
        bulunan = random.choice(["Temiz Su", "Konserve", "Hiçbir şey"])
        karakter["envanter"].append(bulunan)
        print(f"Ormanda arama yaptın ve şunu buldun: {bulunan}")
        if bulunan == "Temiz Su": karakter["susuzluk"] += 30
    elif secim == "3":
        karakter["konum"] = "Kansas City Havaalanı"
        print("Havaalanında eski bir kargo uçağı buldun ama tamir etmen gerek.")
    elif secim == "4":
        print("Silahın dolu. Güvendesin... şimdilik.")

# Oyunu Döngüye Sok
while karakter["saglik"] > 0:
    durum_paneli()
    if karakter["susuzluk"] <= 0 or karakter["aclik"] <= 0:
        karakter["saglik"] -= 20
        print("UYARI: Açlık veya susuzluktan sağlığın azalıyor!")
    
    if karakter["saglik"] <= 0:
        print("Öldün... Kansas City seni yuttu.")
        break
        
    aksiyon_sec()
