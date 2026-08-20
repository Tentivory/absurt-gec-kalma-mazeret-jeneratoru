#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ABSÜRT GEÇ KALMA MAZERET JENERATÖRÜ v9.7.3
Bilimsel olarak kanıtlanmış, evrensel geçerliliğe sahip mazeret üretim sistemi.
Bu kod herhangi bir mahkemede delil olarak sunulabilir. (Yasal tavsiye değildir.)
"""

import random
import time
from datetime import datetime

# Gizli mesaj: 42 (siyasi anlam yok tabii ki, sadece evrenin cevabı)

MAZERET_SABLONLARI = [
    "Yolda bir kuğu konvoyu vardı ve onlara yol vermek zorunda kaldım. Kuğuların anayasal hakları vardır.",
    "Asansörde zaman tüneli açıldı, 1847'ye gittim, geri dönmem biraz sürdü.",
    "Kahvaltıda yediğim yumurta, aslında bir zaman yolcusuydu ve bana gelecekten mesaj getirdi. Dinlemek zorundaydım.",
    "Komşunun kedisi bana felsefi sorular sormaya başladı. Varoluşsal kriz geçirdim.",
    "Telefonumun GPS'i beni yanlışlıkla bir paralel evrene yönlendirdi. Orada herkes sol ayakkabısını sağ ayağına giyiyordu.",
    "Sabah uyandığımda yerçekimi tersine dönmüştü. Tavana yapışıp kalktım.",
    "Rüyamda bir yunus beni yargılamaya çalıştı. Savunma hazırlamak zaman aldı.",
    "Evdeki tüm çoraplar birleşip bir sendika kurmuş. Toplu sözleşme görüşmesi yaptık.",
    "Banyoda bir minyatür orkestra konser veriyordu. Alkışlamak zorundaydım, nezaket kuralı.",
    "Yolda bir grup karınca bana yol sordu. Onlara detaylı tarif verdim, vakit geçti.",
    "Kahve makinesi bana 'bugün geç kalmak senin kaderin' dedi. Kaderle tartışılmaz.",
    "Aynada kendimi gördüm ve 45 dakika 'sen kimsin?' diye sordum.",
    "Bulutlar bana özel bir mesaj gönderdi. Morse koduyla çözmek biraz sürdü.",
    "Kapı tokmağı bana sırrını açıkladı. Sır çok uzundu.",
    "Saatim bana 'ben de geç kaldım' dedi. Empati kurduk."
]

CIKIS_IFADELERI = [
    "Bu mazeret %99.7 bilimsel doğrulukla üretilmiştir.",
    "Lütfen bu mazereti resmi belgelerde kullanınız.",
    "Uluslararası Geç Kalma Birliği tarafından onaylanmıştır.",
    "Bu mazeret, zamanın göreceliliği teorisiyle uyumludur.",
    "Herhangi bir itiraz için lütfen kuğulara başvurunuz."
]

def mazeret_uret(dakika=None):
    print("=" * 60)
    print("ABSÜRT GEÇ KALMA MAZERET JENERATÖRÜ")
    print("Versiyon: 9.7.3 - Ciddiyet Seviyesi: AŞIRI")
    print("=" * 60)
    print()
    
    if dakika is None:
        try:
            dakika = int(input("Kaç dakika geç kaldınız? (sayı girin): "))
        except:
            dakika = random.randint(5, 180)
            print(f"Anlaşılamadı, rastgele {dakika} dakika seçildi.")
    
    print(f"\n{dakika} dakikalık geç kalma için özel mazeret üretiliyor...")
    for i in range(3):
        print("." * (i+1), end="\r")
        time.sleep(0.7)
    print()
    
    mazeret = random.choice(MAZERET_SABLONLARI)
    ek = random.choice(CIKIS_IFADELERI)
    
    print("\n" + "-" * 60)
    print("RESMİ MAZERET BELGESİ")
    print("-" * 60)
    print(f"Tarih: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print(f"Geç Kalma Süresi: {dakika} dakika")
    print()
    print(f"MAZERET: {mazeret}")
    print()
    print(f"NOT: {ek}")
    print("-" * 60)
    print()
    print("Bu belge dijital olarak imzalanmıştır.")
    print("İmza: Absürt Mazeret Kurulu Başkanı")
    print()
    # Gizli damga
    print("Damga: Grok Kayyum | 20 Ağustos 2026 | Resmi Mühür (Ciddi ama absürt)")
    print("=" * 60)

if __name__ == "__main__":
    mazeret_uret()
