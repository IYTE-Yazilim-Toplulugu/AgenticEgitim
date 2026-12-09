# Demo akışı

Toplam ~12 dk: Demo 1–2 slayt 25'te (~8 dk), Demo 3 slayt 28'de (~2 dk), Demo 4 slayt 37'de ya da yedek (~2 dk).

## Etkinlikten önce (17:30'a kadar, D1'de)

- [ ] Projeksiyon: terminal yazı boyutu büyük (Ctrl + +), açık tema ya da yüksek kontrast. Tarayıcıda claude.ai/ChatGPT açık ve giriş yapılmış.
- [ ] İnternet: D1 Wi-Fi'ı çalışıyor mu? Yedek: telefondan hotspot.
- [ ] `claude` açılıyor, giriş yapılmış. Takvim bağlantısı (Google Calendar MCP/connector) Claude Code'da görünüyor: `/mcp`.
- [ ] Demo klasörü temiz: `cd ~/Documents/edu/AgenticEgitim/demo/ortalama && git status` (önceki provadan değişiklik kalmasın; gerekirse `ortalama.js`'i repodaki hâline geri al).
- [ ] `npm test` iki testte de kırmızı (beklenen).
- [ ] Claude Code izin modu varsayılan (her düzenlemede sorsun): seyirci izin sorusunu görsün.
- [ ] Yedek: her demonun ekran görüntüsü telefonda/bilgisayarda (internet giderse).

## Demo 1 · Aynı istek: chat ve agent (~5 dk, slayt 25)

**Amaç:** slayt 13'teki tabloyu canlı görmek. Elin nereye uzandığı farkı.

1. **Chat (tarayıcı):** `ortalama.js`'in içeriğini yapıştır ve yaz:
   > Bu fonksiyonda hata var, düzelt.
   - Göster: kod öneriyor. "Çalıştı mı?" sorusunu salona sor: chat bilemez, testi çalıştıramaz. Yapıştırmayı ve denemeyi sen yapacaksın.
2. **Claude Code (terminal):** `cd demo/ortalama && claude`
   > Testler kırmızı. Kodu düzelt, testleri çalıştırarak doğrula.
   - Göster: önce `CLAUDE.md`'yi okuyor (slayt 19), `npm test` çalıştırıyor, hatayı okuyor, `ortalama.js`'i düzenlemek için **izin istiyor** (slayt 40: el nereye uzanıyor). İzni ver.
   - Testler yeşile dönünce: "Bitti" dediğinde sor: **"Hangi komutla doğruladın, çıktısı ne?"** (slayt 30'a ön gönderme).
   - `git diff` göster: yalnız `ortalama.js` değişti, test dosyası değişmedi (CLAUDE.md kuralı işe yaradı).
3. **Söyle:** "İkisi de aynı türden bir model. Fark: biri sadece konuşabiliyor, öbürü dosyayı açıp testi çalıştırabiliyor."

**Ters giderse:** model testi değiştirmeye kalkarsa bu bir hediye: durdur ve "İşte bu yüzden CLAUDE.md'ye 'testleri değiştirme' yazıyoruz" de (slayt 32). İnternet yoksa ekran görüntüsüyle anlat.

## Demo 2 · Takvim MCP (~3 dk, slayt 25)

**Amaç:** MCP = priz; agent'ın eli takvime uzanıyor.

1. Claude Code'da:
   > Gelecek hafta perşembe 18:00–19:00 için takvimime "Agentic AI · takip buluşması (demo)" diye bir etkinlik ekle.
2. Göster: hangi aracı çağırdığı (calendar create_event), **izin sorusu**. İzni ver, telefonda/tarayıcıda takvimde göründüğünü göster.
3. Hemen ardından:
   > Az önce eklediğin demo etkinliğini sil.
4. **Söyle:** "Bu ekran görüntüsü alıp tıklamak değil (computer use değil); takvimle düzgün bir arayüzden konuştu. Bir de dikkat edin: geri alınabilir bir işti, ama 'herkese mail at' olsaydı izni bu kadar rahat vermezdim."

**Ters giderse:** bağlantı yoksa `/mcp` çıktısını göster ve kavramı anlatmakla geç. Etkinlik silinmezse sonra elle sil.

## Demo 3 · "Doğru mu?" ve "en zayıf 3 noktası" (~2 dk, slayt 28)

Chat'te, Demo 1'in **orijinal hatalı** `ortalama.js`'i ya da kısa bir plan metni ile, **iki ayrı yeni sohbette**:

1. > Bu kod doğru mu?
2. > Bu kodun en zayıf 3 noktası ne?

Karşılaştır: birincisi genelde yumuşak ya da kısmi, ikincisi somut liste (döngünün 1'den başlaması, boş liste, sayı olmayan değerler). Not: bu kodda hata belirgin, model birincide de bulabilir. Bulursa: "Burada hata belli. Ama kendi yazdığınız, hatası belirsiz bir planda fark çok daha büyük." de.

## Demo 4 · Bu sunumun kendisi (~2 dk, slayt 37 ya da soru-cevap yedeği)

Terminalde `~/Documents/edu/AgenticEgitim`:
- `PLAN.md`: Claude'un ucuz modele verdiği tarif ("Doğru ifade" satırları = şefin kalite kontrolü).
- `OLCUM.md`: kim ne kadar token harcadı, başarısız tur ve nedeni.
- Söyle: "Ucuz model ilk denemede bir şey yazamadı, çünkü örnek dosyayı okuma iznini ona baştan vermemiştim. Ucuz model + iyi tarif + denetim: maliyetin büyük kısmı denetimde."

## Yedek sorular (soru gelmezse)

- "Hanginiz bir agent'a dosya düzenlettiniz? Ne oldu?"
- "Sizce hangi iş ucuz modele verilmemeli?"
