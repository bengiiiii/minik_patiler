import pytest
from utils.dogrulama import yas_kontrol, isim_kontrol, tel_kontrol

def test_kucuk_yas():
    with pytest.raises(ValueError):
        yas_kontrol(15)

def test_buyuk_yas():
    with pytest.raises(ValueError):
        yas_kontrol(150)

def test_isim_kontrol():
    with pytest.raises(ValueError):
        isim_kontrol("")

def test_tel_uzunluk():
    with pytest.raises(ValueError):
        tel_kontrol("123")

def test_tel_kontrol():
    with pytest.raises(ValueError):
        tel_kontrol("06111111111")