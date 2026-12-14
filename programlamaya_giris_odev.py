oteller = {
    "Ankara": [
        ("Başkent Pansiyon", 1100),
        ("Anı Otel", 1650),
        ("Kavaklı Otel", 1400),
        ("Hisar Konukevi", 2100),
    ],
    "İstanbul": [
        ("Kıyı Otel", 2300),
        ("Martı Pansiyon", 1700),
        ("Erguvan Otel", 1950),
        ("Vapur Konukevi", 2800),
    ],
    "İzmir": [
        ("Kordon Otel", 2200),
        ("Ege Pansiyon", 1500),
        ("İmbat Otel", 1800),
        ("Zeytin Konukevi", 2600),
    ],
    "Antalya": [
        ("Akdeniz Pansiyon", 1550),
        ("Palmiyeli Otel", 1900),
        ("Lara Konukevi", 2350),
        ("Günbatımı Otel", 2900),
    ],
    "Balıkesir": [
        ("Kazdağı Pansiyon", 1250),
        ("Sarımsaklı Otel", 1600),
        ("Körfez Konukevi", 1950),
        ("Zeytinlik Otel", 2450),
    ],
    "Mersin": [
        ("Limon Pansiyon", 1150),
        ("Sahil Konukevi", 1450),
        ("Kızkalesi Otel", 1850),
        ("Narenciye Otel", 2250),
    ],
}


def pozitif_tam_sayi_al(mesaj):
    while True:
        try:
            sayi = int(input(mesaj))
            if sayi > 0:
                return sayi
        except ValueError:
            pass
        print("Lütfen sıfırdan büyük bir tam sayı gir.")


def tl(tutar):
    return f"{tutar:,}".replace(",", ".") + " TL"


def otel_ara():
    sehirler = list(oteller)
    for sira, sehir in enumerate(sehirler, start=1):
        print(f"{sira}. {sehir}")

    secim = pozitif_tam_sayi_al("Şehir numarası: ")
    while secim > len(sehirler):
        secim = pozitif_tam_sayi_al("Listeden bir şehir numarası seç: ")

    sehir = sehirler[secim - 1]
    gece = pozitif_tam_sayi_al("Kaç gece kalacaksın? ")
    butce = pozitif_tam_sayi_al("Konaklama bütçen kaç TL? ")

    sirali_oteller = sorted(oteller[sehir], key=lambda otel: otel[1])
    print(f"\n{sehir} · {gece} gece · Bütçe {tl(butce)}")

    uygun_oteller = []
    for ad, gecelik_fiyat in sirali_oteller:
        toplam = gecelik_fiyat * gece
        if toplam <= butce:
            uygun_oteller.append((ad, toplam))

    if not uygun_oteller:
        en_ucuz_ad, en_ucuz_gecelik = sirali_oteller[0]
        fark = en_ucuz_gecelik * gece - butce
        print("Bütçene uygun otel bulunamadı.")
        print(f"En ucuz seçenek {en_ucuz_ad}. Bunun için {tl(fark)} daha gerekiyor.")
        return

    print()
    print(f"{'Otel':<22} {'Toplam':>12} {'Kalan bütçe':>14}")
    print("─" * 50)
    for ad, toplam in uygun_oteller:
        print(f"{ad:<22} {tl(toplam):>12} {tl(butce - toplam):>14}")


def tatil_planla():
    baslik = "BÜTÇEME GÖRE TATİL PLANLAYICI"
    print("╭" + "─" * 48 + "╮")
    print(f"│{baslik:^48}│")
    print("╰" + "─" * 48 + "╯")
    print("Otel adları ve fiyatlar örnek olarak verilmiştir.\n")

    while True:
        otel_ara()
        cevap = input("\nYeni arama yapmak ister misin? [evet/hayır]: ").strip().lower()
        while cevap not in ("evet", "hayır", "hayir"):
            cevap = input("Lütfen evet veya hayır yaz: ").strip().lower()
        if cevap in ("hayır", "hayir"):
            print("İyi tatiller!")
            break
        print()


if __name__ == "__main__":
    tatil_planla()
    
