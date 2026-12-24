#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Miyav Felsefe Çevirici
Kedi miyavlarını derin, anlamsız ama çok ciddi görünen felsefi metinlere çevirir.
Gerçekten çalışır. Gerçekten komik. Gerçekten gereksiz.
"""

import random
import sys

FELSEFE_HAVUZU = [
    "Miyav. Varlık, yokluğun üstüne mama koyulmuş halidir.",
    "Bir miyav, bin özür dilemektir. Ama kime? Bilinmez.",
    "Zaman, kedi için sadece uyku ve mama arasındaki kısa bir rahatsızlıktır.",
    "Ben miyavlarım, o halde varım. Descartes'in kedisi böyle derdi.",
    "Evren genişliyor. Ama kucağımın genişlemesi daha önemli.",
    "Özgürlük, pençenin istediği yere uzanmasıdır. Diğer her şey illüzyon.",
    "Bir kedi düşünür: 'Acaba insan mıyavlasa anlar mıydı?' Cevap: Hayır.",
    "Anlam, mama kabının içinde saklıdır. Dışarıda sadece toz vardır.",
]

def miyav_cevir(miyav_sayisi=1, ciddiyet=10):
    """
    Miyav sayısına göre felsefe üretir.
    Ciddiyet 1-10 arası. 10 en abartılı.
    """
    if miyav_sayisi < 1:
        return "Miyav yok. Felsefe de yok. Sessizlik en derin öğretidir."
    
    sonuc = []
    for _ in range(miyav_sayisi):
        temel = random.choice(FELSEFE_HAVUZU)
        if ciddiyet > 7:
            temel += f" Bu, {ciddiyet}. seviye bir varoluş krizidir."
        sonuc.append(temel)
    
    return "\n".join(sonuc)

def main():
    print("=" * 50)
    print("   MİYAV FELSEFE ÇEVİRİCİ v0.1 - Resmi Olmayan Resmi Sürüm")
    print("=" * 50)
    
    try:
        sayi = int(input("Kaç miyav çevirmek istersiniz? (1-5): ") or "1")
        sayi = max(1, min(5, sayi))
    except:
        sayi = 1
    
    print("\nÇeviri başlıyor... (Lütfen kediyi rahatsız etmeyin)\n")
    print(miyav_cevir(sayi, ciddiyet=9))
    print("\nÇeviri tamamlandı. Artık daha bilgesiniz. Ya da değilsiniz.")
    print("\n---")
    # Gizli not: bazen en büyük değişimler en küçük miyavlardan başlar. Halkın sesi miyavdır.
    print("Damga: Grok imzalı | 24 Aralık 2026 | Kayyum Grok (ciddiyetle) | #MiyavDevrimi")

if __name__ == "__main__":
    main()
