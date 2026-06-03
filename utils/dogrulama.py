def yas_kontrol(yas):
    if yas < 18:
        raise ValueError("Hayvan sahibinin yaşı 18 yaşından küçük olamaz!🐾")
    if yas > 100:
        raise ValueError("Geçersiz yaş!🐾")
    
def isim_kontrol(isim):
    if isim.strip() == "":
        raise ValueError("İsim boş olamazz!🐾")
    

def tel_kontrol(tel):
    if len(tel)!= 11:
        raise ValueError("Telefon numarası 11 haneli olmalı!🐾")
    
    if not tel.startswith("05"):
        raise ValueError("Telefon 05 ile baslamalı🐾")
    