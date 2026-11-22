from dataclasses import dataclass, field, asdict

def cerime_hesabla(gun: int, gunluk_cerime: float) -> float:
    return gun * gunluk_cerime


def kitab_adlarini_goster(adlar: list[str]) -> str | None:
    for ad in adlar:
        print(ad)

def sehife_cemi(kitablar: dict[str, int]) -> dict[str, int]:
    return sum(kitablar.values())


@dataclass
class Kitab:
    ad: str
    muellif: str
    sehife_sayi: int
    qiymet: float
    janr: str = "Fantastik"
    def __post_init__(self) -> None:
        if self.sehife_sayi <= 0:
            raise ValueError("Sehife sayi yalniz pozitiv ola biler")
        if self.qiymet < 0:
            raise ValueError("Qiymet menfi olanmaz")
    def melumat(self)->list[str, str, float] | None:
        return f"{self.ad}, {self.muellif}, {self.qiymet}"
    
@dataclass
class Oxucu:
    ad: str
    goturduyu_kitablar: list[str] = field(default_factory = list)
    def kitab_gotur(self,kitab: str) -> None:
        self.goturduyu_kitablar.append(kitab) 
    def kitab_sayi(self) -> int:
        return len(self.goturduyu_kitablar)
    def kitab_qaytar(self, ad: str) -> bool:
        for ktb in self.goturduyu_kitablar:
            if ktb.ad == ad:
                self.goturduyu_kitablar.remove(ktb)
                return True
        return False
    
@dataclass
class Kitabxana:
    ad: str
    kitablar: list[Kitab] = field(default_factory = list)
    def kitab_elave_et(self,kitab: str) -> None:
        self.kitablar.append(kitab)
        
    def kitab_tap(self, ad: list[Kitab]) -> Kitab | None:
        for ktb in self.kitablar:  
            if ktb.ad == ad:
                return ktb
        return None
     
    def kitab_sayi(self) -> int:
        return len(self.kitablar) 
  
kitab1 = Kitab("1984", "George Orwell", 328, 12.50)
kitab2 = Kitab("Alkimyagər", "Paulo Coelho", 208, 10.00, "Roman")

oxucu = Oxucu("Ayxan")

oxucu.kitab_gotur(kitab1)
oxucu.kitab_gotur(kitab2)

print("Evvel:", oxucu.kitab_sayi())
netice = oxucu.kitab_qaytar("1984")

print("Qaytarildi:", netice)
print("Sonra:", oxucu.kitab_sayi())

netice = oxucu.kitab_qaytar("Harry Potter")
print("Tapilmayan kitab:", netice)


kitabxana = Kitabxana("HighCode Kitabxanasi")

kitabxana.kitab_elave_et(kitab1)
kitabxana.kitab_elave_et(kitab2)

print("Kitab sayi: ", kitabxana.kitab_sayi())
netice = kitabxana.kitab_tap("1984")

if netice is not None:
    print("Tapildi: ", netice.melumat())
else:
    print("kitab tapilmadi")
    
    
print(asdict(kitab1))
print(asdict(oxucu))
print(asdict(kitabxana))
print(type(asdict(kitabxana)))
# yanlis_kitab = Kitab("Test", "Muellif", -100, 5.00)

# print(cerime_hesabla(5, 0.50))
# kitab_adlarini_goster(["1984", "Alkimyagər", "Səfillər"])

# print(sehife_cemi({
#     "1984": 328,
#     "Alkimyagər": 208
# }))

print(kitab1)
print(kitab2.melumat())