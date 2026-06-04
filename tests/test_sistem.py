from models.hayvan import Kedi, Kopek
from models.kisi import HayvanSahibi, Veteriner
from services.klinik_servisi import KlinikServisi

def test_senaryo_1_hasta_kayit_ve_randevu():
    klinik = KlinikServisi()
    sahip = HayvanSahibi("ayse", 30, "kadın", "05311111111", "Ankara")
    hayvan = Kedi("minnak", "tekir", "sari", 2, "ayse")
    vet = Veteriner("mehmet", 35, "erkek", "05411111111", "kedi")
    
    sahip.hayvan_ekle(hayvan)
    klinik.hayvan_ekle(hayvan)
    randevu = klinik.randevu_olustur(sahip, hayvan, vet, "2026-06-10", "asi")
    
    assert hayvan in sahip.get_hayvan_dostu()
    assert hayvan in klinik.hayvanlari_listele()
    assert randevu.get_hayvan() == hayvan
    assert randevu.get_veteriner() == vet

def test_senaryo_2_birden_fazla_randevu():
    klinik = KlinikServisi()
    sahip = HayvanSahibi("ali", 25, "erkek", "05511111111", "İzmir")
    kedi = Kedi("pamuk", "van", "beyaz", 3, "ali")
    kopek = Kopek("karabas", "labrador", "sari", 5, "ali")
    vet = Veteriner("zeynep", 40, "kadın", "05611111111", "genel")
    
    sahip.hayvan_ekle(kedi)
    sahip.hayvan_ekle(kopek)
    klinik.hayvan_ekle(kedi)
    klinik.hayvan_ekle(kopek)
    klinik.randevu_olustur(sahip, kedi, vet, "2026-06-11", "kontrol")
    klinik.randevu_olustur(sahip, kopek, vet, "2026-06-12", "asi")
    
    assert len(sahip.get_hayvan_dostu()) == 2
    assert len(klinik.randevulari_listele()) == 2