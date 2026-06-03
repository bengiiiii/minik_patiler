class Kisi:
    def __init__(self,ad,yas,cinsiyet,tel):
        self.__ad = ad
        self.__yas = yas
        self.__cinsiyet = cinsiyet
        self.__tel = tel

    def get_ad(self):
        return self.__ad
    
    def get_yas(self):
        return self.__yas
    
    def get_cinsiyet(self):
        return self.__cinsiyet
    
    def get_tel(self):
        return self.__tel
    
    def __str__(self):
        return f"{self.__ad} | {self.__yas} | {self.__cinsiyet} | {self.__tel}"
    
    # str metodu özel bi metod pythona özgü ,burda print(kisi) dediğimizde direkt bilgileri okuyup gösterebiliyo eğer bunu yazmasaydık kişi bilgisini getirmek icin ayrı bir fonksiyon yazmamız gerekecekti mesela goster() metodu kisi.goster() olurdu ^^^
    #bidee yazdığımız getterların icerisine  iste yas kontrolü telefon numarası uzunluğu gibi kontrolleri ekleyebilrdik ama bunu utils dogrulama dosyasında yapcaz cünkü savunmacı programlama da her dosya tek bir sorumluluk iş yapmalı kisi de biz kisi bilgilerini tutucaz dogrulama da kontrolleri yapcaz..

class HayvanSahibi(Kisi):
    def __init__(self, ad, yas, cinsiyet, tel,adres):
        super().__init__(ad, yas, cinsiyet, tel)
        self.__adres = adres
        self.__hayvan_dostu = []  

    def get_adres(self):
        return self.__adres
    
    def get_hayvan_dostu(self):
        return self.__hayvan_dostu
    
    def hayvan_ekle(self,hayvan):
        self.__hayvan_dostu.append(hayvan)
    
    def __str__(self):
        return  f"{super().__str__()} | {self.__adres}"

# adres ve hayvandostu sonradan eklenen özellikler ama neden adresi init in icine yazdikta hayvandostunu yazmadık?
# adres disaridan gelecek bir bilgi nesne olustururken verilecek mesela aysenin adresi istanbul gibi bastan söylendiği icin __init__ parametresine yaziyoruz;
# hayvan dostu basta bos sonradan dolacak bir liste , yani nesne oluşturulurken aysenin hayvanları sunlar demiyoruz sonradan hayvan kaydedildikçe listeye ekliyoruz o yüzden parametreye yazmiyoruz

class Veteriner(Kisi):
    def __init__(self, ad, yas, cinsiyet, tel,uzmanlik):
        super().__init__(ad, yas, cinsiyet, tel)
        self.__uzmanlik = uzmanlik
    
    def get_uzmanlik(self):
        return self.__uzmanlik
    
    def __str__(self):
        return f"{super().__str__()} | Uzmanlık: {self.__uzmanlik}"
    
# super().__str__() once kalitildigi sinifin (Kisi) str metodunu cagiriyor
# mesela "ayse | 30 | kadin | 5551234567" geliyor
# sonra üstüne kendi ekstra bilgisini ekliyor, tıpkı super().__init__() gibi tekrar yazmıyoruz
    
