from models.hayvan import Hayvan , Kedi, Kopek, Tavsan

#testlerimde kullanabilmem icin bir hazir kedi bilgilerii
hera = Hayvan("hera", "kedi", "sarman", "gri", 3, "bengi")

duman = Kedi("duman","british shorthair","gri",2,"seren")

benekli = Kopek("benekli","Dalmaçyalı","siyah-beyaz",4,"serhat")

pamuk = Tavsan("pamuk","mini lop","beyaz",2,"suat")

def test_yas_kontrolu():
    assert hera.get_yas() == 3, "Hayvan dostumuzun yaş değeri yanlis!"

def test_ad_kontrol()  :
    assert hera.get_ad() == "hera", "İsim tutmadi"

def test_sahip_kontrol():
    assert hera.get_sahip_adi() == "bengi", "Hayvan dostumuzun sahibinin ismi doğru değil!"    

def test_str_kontrolu():
    assert "hera" in str(hera), "str metodu dogru calismiyor"

def test_kedi_ses():
    assert duman.ses_cikar() == "meoww!", "Bir kedi böyle ses cikarmazz bi yanlislik olmus:)"

def test_tur_kontrol():
    assert duman.get_tur() == "kedi", "Tür bilgisi yanlis dumanin türü kedi olmalı"   

def test_kopek_ses():
    assert benekli.ses_cikar() == "hav havv!","bir köpek böyle ses cikarmazz!"

def test_kopek_tur_kontrol():
    assert benekli.get_tur() == "kopek"," Tür bilgisi yanlis benekli bir köpekk."

def test_tavsan_ses():
    assert pamuk.ses_cikar() == "...🥕","tavsan böyle bi ses cikarmiyoo"

def test_kedi_isim_kontrol():
    assert duman.get_ad() == "duman","Kedimizin ismini doğru getirmedi"
