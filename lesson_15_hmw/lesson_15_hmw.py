class Istifadeci:
    def __init__(self, ad, email):
        self.ad = ad
        self.email = email
    def melumat_goster(self):
        return f"Ad: {self.ad} | Email: {self.email}"
    
    @classmethod
    def metnden_yarad(cls, melumat):
        
        ad, email = melumat.split(";")
        return cls(ad, email)
        
class Telebe(Istifadeci):
    def __init__(self, ad, email, bal):
        super().__init__(ad, email)
        self.bal = bal
    def melumat_goster(self):
        esas_mel = super().melumat_goster()
        return f"{esas_mel} | Bal: {self.bal}"
    
    @staticmethod
    
    def bal_duzgundur(bal):
        return bal >= 0 and bal <= 100
    @property
    
    def bal(self):
        return self._bal
    
    @bal.setter
    
    def bal(self, yeni_bal):
        if not self.bal_duzgundur(yeni_bal):
            raise ValueError("Bal 0 ilə 100 arasında olmalıdır")
        self._bal = yeni_bal
    
    def bal_artir(self, xal):
        self.bal = self.bal + xal
        if self.bal > 100:
            raise ValueError("Bal 100-ü keçə bilməz")
        elif xal < 0:
            raise ValueError("Artırılan xal mənfi ola bilməz")
        self._bal = self.bal
class Muellim(Istifadeci):
    def __init__(self, ad, email, ixtisas):
        super().__init__(ad, email)
        self.ixtisas = ixtisas
    def melumat_goster(self):
        esas_mel = super().melumat_goster()
        return f"{esas_mel} | Ixtisas: {self.ixtisas}"

class Kurs:
    def __init__(self, ad, muellim):
        self.ad = ad
        self.muellim = muellim
        self.telebeler = []   
    def telebe_elave_et(self, telebe):
        if telebe in self.telebeler:    
            return
        self.telebeler.append(telebe)
        
    def telebeleri_goster(self):
        if not self.telebeler:
            print("Kursda tələbə yoxdur")
            return
        for telebe in self.telebeler:
            print(telebe.ad, telebe.bal)

            
    def ortalama_bali(self):
        sum = 0
        if len(self.telebeler) == 0:
            return
        for t in self.telebeler:
            sum += t.bal
        return sum / len(self.telebeler)
print(Telebe.bal_duzgundur(80))
print(Telebe.bal_duzgundur(100))
print(Telebe.bal_duzgundur(-5))
print(Telebe.bal_duzgundur(150))


muellim = Muellim("Elvin", "elvin@example.com", "Python Backend")
kamran = Telebe("Kamran", "kamran@mail.com", 80)
lale = Telebe("Lalə", "lale@mail.com", 90)

print(kamran.bal_artir(10))
kurs = Kurs("Python Backend Development", muellim)

kurs.telebe_elave_et(kamran)
kurs.telebe_elave_et(lale)
kurs.telebe_elave_et(kamran)     
kurs.telebeleri_goster()
print("Orta bal:", kurs.ortalama_bali())


try:
    kamran.bal = 120
except ValueError as xeta:
    print("Xəta:", xeta)
print("Kamran bal:", kamran.bal) 


aysel = Istifadeci.metnden_yarad("Aysel;aysel@example.com")
print(aysel.ad, "|",aysel.email)
# tl = Istifadeci.metnden_yarad("Aysel; aysel@emaple.com")
# print(tl.ad, "|",tl.email)
# tl = Istifadeci.metnden_yarad("Murad; murad@emaple.com")
# print(tl.ad, "|",tl.email)


# print(telebe.bal)
# telebe.bal = 95
# print(telebe.bal)
# try:
#     telebe.bal = 120
# except ValueError as xeta:
#     print("Xəta:", xeta)
# print(telebe.bal)
# istifadeciler = [
#     Telebe("Kamran", "kamran@example.com", 80),
#     Telebe("Lale", "lale@example.com", 90),
#     Muellim("Elvin", "elvin@example.com", "Python Backend")
# ]
# def istifadecileri_goster(istifadeciler):      
#     for ist in istifadeciler:
#         print(ist.melumat_goster())
# istifadecileri_goster(istifadeciler)
# print(telebe.melumat_goster())
# print(muellim.melumat_goster())
# print(telebe.ad)
# print(telebe.email)
# print(telebe.bal)
# print(muellim.ad)
# print(muellim.email)
# print(muellim.ixtisas