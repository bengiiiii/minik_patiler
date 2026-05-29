class Hayvan:
    def __init__(self,ad, tur, cins, renk, yas, sahip_adi):
        self.__ad = ad 
        self.__tur = tur
        self.__cins = cins
        self.__renk = renk
        self.__yas = yas
        self.__sahip_adi = sahip_adi

        #2 alt cizgi ekledim cünküü disaridan herkes erismesini istemiyoruz 
    #diğer dosyalarımdan ulasabilmem icin getter yaziyorruz simdii..
    #get yerine getir bile yazabilrmisim bu metod değil getter diye adlandirdiğimz kendi olusturduğumuz fonksiyonun ismi
    def  get_ad(self):
        return self.__ad

    def get_tur(self):
        return self.__tur  
    
    def get_cins(self):
        return self.__cins
    
    def get_renk(self):
        return self.__renk
    
    def get_yas(self):
        return self.__yas
    
    def get_sahip_adi(self):
        return self.__sahip_adi
    
    def __str__(self):
        return f"{self.__ad} | {self.__tur} | {self.__cins} | {self.__renk} | {self.__yas} yaş | Sahip {self.__sahip_adi}"
    

class Kedi(Hayvan):
    def __init__(self, ad, cins, renk, yas, sahip_adi):
        super().__init__(ad, "kedi", cins, renk, yas, sahip_adi)

    def ses_cikar(self):
        return "meoww!"
    
class Kopek(Hayvan):
    def __init__(self, ad, cins, renk, yas, sahip_adi):
        super().__init__(ad,"kopek", cins, renk, yas, sahip_adi)    

    def ses_cikar(self):
        return "hav havv!"    
    
class Tavsan(Hayvan):
    def __init__(self, ad, cins, renk, yas, sahip_adi):
        super().__init__(ad, "tavsan", cins, renk, yas, sahip_adi)    

    def ses_cikar(self):
        return "...🥕"    

