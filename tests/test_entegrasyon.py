from models.hayvan import Kedi
from models.kisi import HayvanSahibi, Veteriner
from services.klinik_servisi import KlinikServisi, Randevu
from utils.dogrulama import yas_kontrol, tel_kontrol

#testimizi yapabilmek icin test nesnelerimizi olusturuyoruzz
klinik = KlinikServisi()
hekim_gökhan = Veteriner("gökhan",28,"erkek","05222222222","kedi")
bengi = HayvanSahibi("bengi", 22, "kadın", "05111111111", "Adana")
hera = Kedi("hera", "sarman", "turuncu", 3, "bengi")

def test_sahip_hayvan_ekleme():
    #sahibine hayvan ekliyoruz
    bengi.hayvan_ekle(hera)
    #sahibin hayvan listesinde hera var mı
    assert hera in bengi.get_hayvan_dostu()

def test_klinik_hayvan_ekleme():
    klinik.hayvan_ekle(hera)
    assert hera in klinik.hayvanlari_listele()

def test_klinik_randevu_olusturma():
    klinik.randevu_olustur(bengi, hera, hekim_gökhan,"4.06.2026","iç-dış parazit aşısı")
    assert len(klinik.randevulari_listele()) == 1


def test_klinik_sahip_hayvan():
    bengi.hayvan_ekle(hera)
    klinik.hayvan_ekle(hera)
    randevu = klinik.randevu_olustur(bengi, hera, hekim_gökhan,"4.06.2026","iç-dış parazit aşısı")
    assert  randevu.get_sahip() == bengi

def test_klinik_veteriner_randevu():
    randevu = klinik.randevu_olustur(bengi, hera, hekim_gökhan,"4.06.2026","iç-dış parazit aşısı")
    assert  randevu.get_veteriner() == hekim_gökhan