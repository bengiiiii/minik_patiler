from models.hayvan import Hayvan

#testlerimde kullanabilmem icin bir hazir kedi bilgilerii
hera = Hayvan("hera", "kedi", "melez", "gri", 3, "bengi")

def test_yas_kontrolu():
    assert hera.get_yas() == 3, "Hayvan dostumuzun yaş değeri yanlis!"

def test_ad_kontrol()  :
    assert hera.get_ad() == "hera", "İsim tutmadi"

def test_sahip_kontrol():
    assert hera.get_sahip_adi() == "bengi", "Hayvan dostumuzun sahibinin ismi doğru değil!"    

def test_str_kontrolu():
    assert "hera" in str(hera), "str metodu dogru calismiyor"