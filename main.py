from models.hayvan import Kedi, Kopek, Tavsan
from models.kisi import HayvanSahibi, Veteriner
from services.klinik_servisi import KlinikServisi
from utils.dogrulama import yas_kontrol, isim_kontrol, tel_kontrol

def main():
    klinik = KlinikServisi()
    
    while True:
        print("\n=== 🐾 MİNİK PATİLER VETERİNER KLİNİĞİ 🐾 ===")
        print("1. Hayvan Kaydı Ekle")
        print("2. Randevu Oluştur")
        print("3. Kayıtlı Hayvanları Listele")
        print("4. Randevuları Listele")
        print("5. Çıkış")
        
        secim = input("\nSeçiminiz: ")
        
        if secim == "1":
            try:
                ad = input("Hayvan adı: ")
                isim_kontrol(ad)
                tur = input("Tür (kedi/kopek/tavsan): ")
                cins = input("Cinsi: ")
                renk = input("Rengi: ")
                yas = int(input("Yaşı: "))
                sahip = input("Sahibinin adı: ")

                if tur == "kedi":
                    hayvan = Kedi(ad, cins, renk, yas, sahip)
                elif tur == "kopek":
                    hayvan = Kopek(ad, cins, renk, yas, sahip)
                else:
                    hayvan = Tavsan(ad, cins, renk, yas, sahip)

                klinik.hayvan_ekle(hayvan)
                print(f"✅ {ad} kaydedildi!")

            except ValueError as e:
                print(f"❌ Hata: {e}")

        elif secim == "2":
            try:
                hayvanlar = klinik.hayvanlari_listele()
                if not hayvanlar:
                    print("❌ Önce hayvan kaydı ekleyin lütfenn ^^")
                    continue

                print("Kayıtlı hayvanlar:")
                for i, h in enumerate(hayvanlar):
                    print(f"{i+1}. {h.get_ad()}")

                idx = int(input("Hayvan seçin (numara): ")) - 1
                hayvan = hayvanlar[idx]

                sahip_ad = input("Sahip adı: ")
                isim_kontrol(sahip_ad)
                sahip_yas = int(input("Sahip yaşı: "))
                yas_kontrol(sahip_yas)
                sahip_tel = input("Sahip telefonu: ")
                tel_kontrol(sahip_tel)
                sahip_adres = input("Sahip adresi: ")
                sahip = HayvanSahibi(sahip_ad, sahip_yas, "belirtilmedi", sahip_tel, sahip_adres)

                vet_ad = input("Veteriner adı: ")
                vet = Veteriner(vet_ad, 30, "belirtilmedi", "05000000000", "genel")

                tarih = input("Randevu tarihi (YYYY-MM-DD): ")
                sebep = input("Randevu sebebi: ")

                klinik.randevu_olustur(sahip, hayvan, vet, tarih, sebep)
                print("✅ Randevu oluşturuldu ^^")

            except ValueError as e:
                print(f"❌ Hata: {e}")

        elif secim == "3":
            hayvanlar = klinik.hayvanlari_listele()
            if not hayvanlar:
                print("❌ Kayıtlı hayvan yok ^^")
            for h in hayvanlar:
                print(h)

        elif secim == "4":
            randevular = klinik.randevulari_listele()
            if not randevular:
                print("❌ Görüntüleyebileceğimiz bir randevu yok ^^")
            for r in randevular:
                print(r)

        elif secim == "5":
            print("Patiyle kalınn! 🐾")
            break

if __name__ == "__main__":
    main()