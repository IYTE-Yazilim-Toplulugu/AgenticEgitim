# Ölçüm: bu sunum nasıl yapıldı (token / kota)

Kaynak: Claude için oturum kaydındaki `usage` alanları (API çağrısı başına, toplam); Hydrogen için `agy --output-format json` çıktısındaki `usage`; kota için `agy usage` (yalnız tam yüzde).

## Kota (agy usage, Gemini havuzu)
- Başlangıç (2026-12-09 15:00): haftalık %99, 5 saatlik %100.
- Bitiş (15:35, tüm Hydrogen işleri dahil): haftalık %96, 5 saatlik %93. Bu sunum Gemini haftalık kotasının ~%3'ünü tuttu.

## Claude (Opus 5.5, şef)
- Plan aşaması sonu (15:10, araştırma + PLAN.md + denemeler): 30 çağrı · output 26.582 · cache okuma 2.543.352 · cache yazma 94.160 · önbelleksiz input 70.

## Hydrogen (gemini-4-hydrogen-high, işçi)
- Deneme "Merhaba": input 10.615 · output 63 · thinking 61 (agy'nin sistem promptu tek başına ~10,6k).
- Görsel denemesi (beyin, 2 tur): input 39.813 + 15.075 · output 2.685 + 1.166.
- Slayt turu 1 (15:07, başarısız): Frontend örnek dosyasını okuma izni headless modda reddedildi, hiçbir şey yazılmadı. input 17.236 · output 386 · thinking 229 · cache okuma 10.710 · 4,9 sn. Ders: agent'a ne okuyabileceğini baştan söylemek gerek.
- Görseller (4 adet, tek çağrı, alt ajanlarla paralel, 99 sn): input 51.736 · output 6.316 · thinking 2.752 · cache okuma 231.107. İlk denemede hepsi kullanılabilir, düzeltme turu yok.
- Slayt turu 2 (15:10, başarılı, 135 sn): input 80.964 · output 25.531 · thinking 15.294 · cache okuma 656.075. 44 slayt, her bölümden sonra kendi build'ini çalıştırdı.
- Düzeltme turu 1 (15:25, 6 madde: yazı boyutu, otomatik link, 4 içerik düzeltmesi; 393 sn): input 157.826 · output 46.590 · thinking 23.005 · cache okuma 2.566.709. Taşma kontrolü için kendi Playwright ölçüm betiğini yazıp çalıştırdı; turun pahalı olmasının ana nedeni bu.
- Claude, inceleme + konuşma metni + demo + README sonrası (15:35): 73 çağrı · output 59.845 · cache okuma 9.272.359 · cache yazma 174.166 · önbelleksiz input 162. Toplam input ≈ 9,45M, %98'i önbellekten.

## Özet (slayt 37'deki tablo)
| | Input | Output | Tur |
|---|---|---|---|
| Claude (araştırma, plan, denetim, konuşma metni) | 9,4M (%98 önbellek) | 60k | 73 çağrı |
| Hydrogen (slaytlar) | 3,5M (%93 önbellek) | 73k (+38k düşünme) | 3 tur: 1 boşa, 1 düzeltme |
| Hydrogen (4 görsel) | 283k | 6k | 1 tur |

Gözlem: en çok token'ı şef harcadı; uzun sohbette her tur bütün bağlamı yeniden gönderiyor (önbellek ucuzlatıyor). Claude rakamı yalnız bu sunum değil, aynı oturumdaki araştırma (yazı/tweet okuma) ve konuşma metnini de içeriyor. Ölçümden sonra yapılan küçük düzeltmeler (tablo sığdırma, notlar) dahil değil.
