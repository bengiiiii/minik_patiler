from models.kisi import Kisi ,HayvanSahibi ,Veteriner
from models.hayvan import Kedi

hera = Kedi("hera","sarman","turuncu",3.5,"bengi")

bengi = HayvanSahibi("bengi",22,"kadın","05111111111","Adana")

bengi.hayvan_ekle(hera)

hekim_gökhan = Veteriner("gökhan",28,"erkek","05222222222","kedi")

def test_ad_kontrol():
    assert bengi.get_ad() =="bengi", "hayvan sahibinin isim bilgisi doğru gelmiyor"

def test_adres_kontrol():
    assert bengi.get_adres() == "Adana","Hayvan sahibinin adres bilgisi doğru gelmedi"

def test_str_kontrol():
    assert "bengi" in str(bengi),"str metodu düzgün çalişmiyo"

def test_hayvan_ekleme():
    assert len(bengi.get_hayvan_dostu()) == 1,"hayvan listesi bos olamalı"

def test_uzmanlik_kontrol():
    assert hekim_gökhan.get_uzmanlik() == "kedi" ,"Veteriner Hekimin uzmanlık bilgisi yanlıs geldi"

def test_vet_tel_kontrol():
    assert hekim_gökhan.get_tel() =="05222222222","Veteriner iletişim bilgisi yanlis geliyor"

