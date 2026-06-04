from models.hayvan import Hayvan
from models.kisi import HayvanSahibi, Veteriner

class Randevu:
    def __init__(self,sahip, hayvan, veteriner, tarih, sebep):
        self.__sahip = sahip
        self.__hayvan = hayvan
        self.__veteriner = veteriner
        self.__tarih = tarih
        self.__sebep = sebep


    def get_sahip(self):
        return self.__sahip
    
    def get_hayvan(self):
        return self.__hayvan
    
    def get_veteriner(self):
        return self.__veteriner
    
    def get_tarih(self):
        return self.__tarih
    
    def get_sebep(self):
        return self.__sebep
    
    def __str__(self):
        return (f"Randevu | Sahip: {self.__sahip.get_ad()} | "
                f"Hayvan: {self.__hayvan.get_ad()} | "
                f"Veteriner: {self.__veteriner.get_ad()} | "
                f"Tarih: {self.__tarih} | "
                f"Sebep: {self.__sebep}")
    
class KlinikServisi:
    def __init__(self):
        self.__hayvanlar = []
        self.__randevular = []

    def hayvan_ekle(self,hayvan):
        self.__hayvanlar.append(hayvan)

    def randevu_olustur(self, sahip, hayvan, veteriner, tarih, sebep):
        randevu = Randevu(sahip, hayvan, veteriner, tarih, sebep)
        self.__randevular.append(randevu)
        return randevu
    
    def randevulari_listele(self):
        return self.__randevular
    
    def hayvanlari_listele(self):
        return self.__hayvanlar

