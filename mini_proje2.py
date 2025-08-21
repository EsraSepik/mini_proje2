import time
import random

class Bilgisayar():
    def __init__(self, bilgisayar_durum="Kapalı", bilgisayar_ses=0,
                 depolama=500, batarya=100, uygulama_listesi=["Chrome"],
                 aktif_uygulama="Chrome", ram=8, islemci="Intel"):
        self.bilgisayar_durum = bilgisayar_durum
        self.bilgisayar_ses = bilgisayar_ses
        self.depolama = depolama  # GB cinsinden
        self.batarya = batarya  # Yüzde olarak
        self.uygulama_listesi = uygulama_listesi
        self.aktif_uygulama = aktif_uygulama
        self.ram = ram  # GB cinsinden
        self.islemci = islemci  # Örnek: Intel, AMD
        self.kanal_listesi = []  # Kanal listesi ekleniyor

    def bilgisayar_ac(self):
        if self.bilgisayar_durum == "Açık":
            return "Bilgisayar zaten açık"
        else:
            self.bilgisayar_durum = "Açık"  # Hata düzeltildi
            return "Bilgisayar açılıyor.."

    def ses_ayarları(self):
        print(f"Mevcut Ses Seviyesi: {self.bilgisayar_ses}")  # Başlangıçta mevcut ses seviyesi
        while True:
            cevap = input("Sesi azalt: '<'\nSesi arttır: '>'\nÇıkış: çıkış\n")
            if cevap == "<":
                if self.bilgisayar_ses > 0:
                    self.bilgisayar_ses -= 10  # Her seferinde 10 azaltıyoruz
                    print(f"Ses azaldı. Yeni Ses: {self.bilgisayar_ses}")
                else:
                    print("Ses zaten en düşük seviyede.")
            elif cevap == ">":
                if self.bilgisayar_ses < 100:
                    self.bilgisayar_ses += 10  # Her seferinde 10 arttırıyoruz
                    print(f"Ses arttı. Yeni Ses: {self.bilgisayar_ses}")
                else:
                    print("Ses zaten en yüksek seviyede.")
            elif cevap == "çıkış":
                print(f"Ses Güncellendi: {self.bilgisayar_ses}")
                break
            else:
                print("Geçersiz giriş. Lütfen '<', '>', veya 'çıkış' girin.")

    def depolama_ekle(self, miktar):
        if self.depolama + miktar <= 1000:
            self.depolama += miktar
            return f"Depolama {miktar}GB arttırıldı. Yeni depolama: {self.depolama}GB"
        else:
            return f"Depolama kapasitesi aşılamaz."

    def batarya_durumu(self):
        return f"Batarya durumu: {self.batarya}"

    def sarj_et(self):
        if self.batarya < 100:
            self.batarya += 10
            return f"Batarya şarj ediliyor.. Batarya durumu: {self.batarya}"
        else:
            return f"Batarya zaten tam şarj olmuş durumda"

    def kanal_ekle(self, Kanal_ismi):
        print("Kanal ekleniyor..")
        time.sleep(1)
        self.kanal_listesi.append(Kanal_ismi)

    def rastgele_uygulama(self):
        rastgele = random.randint(0, len(self.uygulama_listesi)-1)
        self.aktif_uygulama = self.uygulama_listesi[rastgele]
        return f"Şu anki aktif uygulamalar: {self.aktif_uygulama}"

    def performans_durumu(self):
        return f"RAM: {self.ram}GB | İşlemci: {self.islemci}"

    def uygulama_ekle(self, uygulama_ismi):
        self.uygulama_listesi.append(uygulama_ismi)
        print(f"{uygulama_ismi} uygulaması eklendi.")

    def __len__(self):
        return len(self.uygulama_listesi)

    def __str__(self):
        return f"Bilgisayar durumu: {self.bilgisayar_durum}\nBilgisayar ses: {self.bilgisayar_ses}\nDepolama: {self.depolama}GB\nBatarya: {self.batarya}%\nUygulama Listesi: {self.uygulama_listesi}\nAktif Uygulama: {self.aktif_uygulama}"

# Ana kod
bilgisayar = Bilgisayar()

print("""
Bilgisayar Uygulaması:

1. Bilgisayar aç
2. Ses ayarları
3. Uygulama Ekle
4. Depolama ekle
5. Batarya durumu
6. Şarj et
7. Rastgele uygulama
8. Performans durumu
9. Bilgisayar Bilgileri

Çıkmak için 'q'ya basın.
""")

while True:
    işlem = input("İşlemi seçiniz: ")

    if işlem == "q":
        print("Programdan çıkılıyor..")
        break
    elif işlem == "1":
        print(bilgisayar.bilgisayar_ac())
    elif işlem == "2":
        bilgisayar.ses_ayarları()
    elif işlem == "3":
        uygulama_ismi = input("Eklemek istediğiniz uygulama ismini giriniz: ")
        bilgisayar.uygulama_ekle(uygulama_ismi)
    elif işlem == "4":
        miktar = int(input("Eklenecek depolama miktarını giriniz (GB): "))
        print(bilgisayar.depolama_ekle(miktar))
    elif işlem == "5":
        print(bilgisayar.batarya_durumu())
    elif işlem == "6":
        print(bilgisayar.sarj_et())
    elif işlem == "7":
        print(bilgisayar.rastgele_uygulama())
    elif işlem == "8":
        print(bilgisayar.performans_durumu())
    elif işlem == "9":
        print(bilgisayar)  # Bilgisayar bilgileri burada gösterilir
    else:
        print("Geçersiz işlem....")
