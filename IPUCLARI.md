# Slayt ipuçları (sunucu notları)

Sunarken bakılacak kısa notlar: **Sor → senaryo [tık] → Neden → Ne yapmalı.** Tam metin: `KONUSMA.md`. Bu dosya `slides.md` notlarına basılır (`notlar.py IPUCLARI.md`).

## Açılış

**1 · Kapak**
Hoş geldiniz arkadaşlar · bugün AI'ı sohbetten çıkarıp iş yaptıran araca çeviriyoruz
Sonunda: kafada bir model + yarın uygulayacağınız 5 alışkanlık

**2 · "Düzelttin mi?" "Evet."**
Diyaloğu oku, sus · "Bunu yaşamayan var mı?"
[tık] Yalan söylemedi, gerçekten düzelttiğini sanıyor
"Neden olduğunu sonunda siz söyleyeceksiniz, aklınızda tutun"

**3 · Bugünün rotası**
4 durak + soru-cevap · ilk kısım teori, sonra araç, sonra nasıl konuşulur, sonra ileri
"Soruları beklemeyin, aklınıza geldiği an sorun"

**4 · Slogan**
Aynı model biriyle harika, öbürüyle saçma · fark modelde değil, önüne ne koyduğunuzda
"Bugün bunu nasıl kontrol edeceğinizi göreceğiz"

## 1 · Temeller

**5 · Bölüm kapağı**
25 dk teori · "bunu anlarsanız gerisi 'tabii ki' diye oturacak"

**6 · Beyin, masa, el kolu**
Sor: "Bir AI'a mesaj attığınızda aslında kaç parça çalışıyor?"
Beyin = düşünen · masa = önünde duran her şey, masada olmayanı bilmez · el kolu = dünyaya uzanan
**Neden:** bir şey ters gidince "model aptal" değil, "masada ne vardı, el nereye uzanıyordu?" diye sorun

**7 · Token nedir?**
Sor: "Model metni harf harf mi okuyor?" · hayır, kelime parçası
Örneğe göster: Türkçe kelime kaç parçaya bölünüyor
**Neden önemli:** fiyat da masa boyutu da token'la ölçülür · Türkçe daha pahalı (ekler + İngilizce sözlük)
[tık] **Ne yapmalı:** Türkçe yazın ama uzatmayın, teknik terim İngilizce kalabilir

**8 · Input ve output**
Input = siz gönderiyorsunuz · output = model yazıyor
Sor: "Hangisi pahalı?" · output, çünkü tek tek üretiliyor; input toplu okunuyor
**Ne yapmalı:** "kısa cevap ver", "yalnız değişen satırları göster"

**9 · Her mesajda bütün sohbet yeniden gider**
Sor: "Bu ne demek?" · diyelim ki chat'i açtım, bir mesaj attım: sadece o gitti, yanıt geldi
[tık] 2. mesaj: 1. mesajım + cevabı + yeni mesaj beraber gidiyor
[tık] 3. mesaj: 1 + cevabı + 2 + cevabı + 3, hepsi yeniden
**Neden:** modeller hafızasızdır arkadaşlar, sadece token üretme makinesi · hatırlatmanın tek yolu metni masaya tekrar koymak · önbellek bunu ucuzlatır ama masa yine dolar
**Ne yapmalı:** bundan ötürü, özellikle kod yazarken yeni bir işe geçince yeni chat açın

**10 · Context = masa**
Sor: "Masada neler var?" · listeyi okuyun: sistem promptu, CLAUDE.md, geçmiş, araç çıktıları, sizin prompt'unuz
[tık] Prompt, masaya sizin koyduğunuz kısım, çoğu zaman en küçüğü · bu oturumda ben tek kelime yazmadan masa 45 bin token'dı, benim mesajlarım birkaç yüz
Masa sınırlı · dolunca eskiler düşer, uzun sohbette ilk kurallar silikleşir
**Neden:** "model aptallaştı" dediğiniz anların çoğu masanın dolması

**11 · Masa dolunca ne yapmalı?**
Bir konu = bir sohbet · uzun işte "şu ana kadarı özetle" → yeni sohbete taşı
Hep yazdığınız kural → dosyaya (birazdan CLAUDE.md) · bütün repoyu değil ilgili dosyaları verin

**12 · Harness = el kolu**
Sor: "Mesajınızı modele kim götürüyor?" · harness: modelin etrafındaki program
Chat kutusu: el sadece sohbete uzanıyor, kopyala-yapıştırı siz yapıyorsunuz
Agent kutusu: el dosyaya, terminale, takvime uzanıyor, sonucu kendisi görüyor
[tık] ChatGPT de bir harness · fark elin nereye uzandığında

**13 · Chat ve agent: aynı istek**
Tabloyu satır satır oku · son satır önemli: agent hatayı kendisi okuyup tekrar deniyor
**Tanım:** agent = döngü içinde araç kullanan model
"Bu döngü hem gücü hem riski getiriyor, ikisini de konuşacağız"

## 2 · Agent araçları

**14 · Bölüm kapağı**
Örnekler Claude Code üzerinden, fikirler hepsinde aynı

**15 · Terminaldeki agent'lar**
Claude Code, Codex, Gemini CLI / Antigravity · editörde Cursor, Copilot
"Hangisi olduğu değil, kavramlar önemli: biri çıkar biri batar, masa ve el kolu hepsinde var"

**16 · Agent döngüsü**
Oku → düşün → araç çağır → sonucu gör → tekrar · bitince ya da size soru sorunca çıkar
**Neden pahalı:** her tur yine bir mesaj → slayt 9 → masa her turda büyür

**17 · El kolunu incelt (bu hafta)**
Sor: "Agent'a daha çok kural mı lazım, daha az mı?"
Microsoft Freehand: sadece shell + hafıza + sayaç → güçlü modelde Claude Code, Codex harness'larını geçti, daha ucuza
Lance Martin (Anthropic), salı günü: eski kurallar yeni modelde ölü ağırlık · Claude Code sistem promptunun %80'ini sildi
[tık] **Ama:** zayıf modelde tersi, o yönlendirme ister

**18 · Bu sizin için ne demek?**
Güçlü modele adım adım tarif değil, hedef + sınır
CLAUDE.md'yi şişirmeyin (her satır her tur) · ara ara "bu kural hâlâ gerekli mi?"
Geri alınamaz iş (silme, gönderme, ödeme) → yine onay

**19 · CLAUDE.md = agent'ların README'si**
README insan için, CLAUDE.md agent için: nasıl çalışır, nasıl test edilir, neye dokunulmaz
**Neden:** her sohbette tekrar yazmak yerine bir kez dosyaya · harness her turda masaya koyuyor
Codex vb. → AGENTS.md

**20 · İyi bir CLAUDE.md**
Örneği oku: komut, yasak, proje kuralı · hepsi modelin kendi bilemeyeceği şeyler
"Temiz kod yaz" = boşa token, zaten biliyor
Benim asistan: CLAUDE.md tek satır → AGENTS.md · hangi agent'ı açsam aynı dosya

**21 · Skills**
Sor: "50 talimat paketiniz var, hepsini masaya mı koyarsınız?"
Başta yalnız ad + açıklama · gövde lazım olunca açılır
Kütüphane kataloğu: önce künye, gerekince kitap

**22 · MCP = standart priz**
Agent'ı takvim, Drive, GitHub'a bağlayan ortak priz · bir kez yazılır, her agent takar
**Karıştırmayın:** MCP ≠ computer use · MCP düzgün arayüz, computer use ekran görüntüsü + fare
"Birazdan demoda görelim" · Demo 2: takvime MCP ile etkinlik ekle, sonra sil

**23 · Hooks**
"Her X olunca Y yap": düzenleme sonrası formatter, tehlikeli komut öncesi kontrol
**Neden:** hook'u model değil harness çalıştırır → model unutsa da olur
**Ne yapmalı:** prompt'a "sakın unutma" yazdığınız her şey hook adayı

**24 · Efor ayarı**
Cevaptan önce ne kadar düşüneceği · yüksek = iyi plan ama çok token ve süre
**Ne yapmalı:** basit iş düşük, tasarım / zor hata yüksek · her şeye max = para yakmak

**25 · Demo**
"Şimdi bunu demoda görelim" · Demo 1: aynı istek, chat ve agent · Demo 2: takvime MCP ile etkinlik ekle, sonra sil
→ DEMO.md Demo 1 + 2 (~8 dk)
Sonra 5 dk mola

## 3 · Nasıl konuşulur

**26 · Bölüm kapağı**
Aynı araçla biri harika sonuç alıyor, biri almıyor · fark burada

**27 · İyi bir prompt'un 4 parçası**
Sor: "Prompt'u kim yazıyor?" · masada en küçük kısım ama tek sizin kontrolünüzdeki
Ne · neden · sınır · bitti · dördünü yazın
[tık] Zayıf modele "nasıl"ı da yazın (adım adım, örnek) · güçlü niyeti okur ama bilgiyi yine siz verirsiniz

**28 · Aynı iş, üç prompt**
Sor: "Duyuru yaz" deseniz ne gelir? · ortalama bir metin, ne olduğunu bilmiyor
[tık] Zayıf model: biçim + örnek → kalıbı kopyalar, tutarlı olur
[tık] Güçlü model: hedef + kitle + sınır → nasıl yapacağını kendisi bulur
[tık] Zayıfa "nasıl", güçlüye "neden" · slayt 18'i hatırlatın: hedef + sınır

**29 · "Doğrula" deme, "eleştir" de**
Sor: "Bu doğru mu?" deyince ne gelir? · "evet, doğru görünüyor"
**Neden:** model size katılmaya meyilli, evet/hayır sorusu "evet"e çeker
**Ne yapmalı:** "en zayıf 3 noktası ne?" → somut sorunlar
"Şimdi bunu demoda görelim" · Demo 3: aynı kod, iki soru, iki cevap → DEMO.md (~2 dk)

**30 · Bir projeye nasıl başlanır?**
Tartış → yol haritası → PLAN.md → uygula → diff
Kod yazdırmadan önce: "neyi yanlış varsayıyorum, başka seçenek ne?"
**Neden dosya:** sohbet kayar, dosya kaymaz · benim akış: Claude plan, başka agent uygular, Claude diff inceler (bu sunum da böyle)

**31 · "Bitti"ye güvenme**
Kancaya dön: "Düzelttin mi?" "Evet." · "bitti" iddia, kanıt değil
Kanıt: diff (ne değişti) · test (çalışıyor mu) · git (geri dönebilir miyim)
Gerçek örnek: "aynen kaydettim" dedi, metin ~100 kelime farklıydı
**Ne yapmalı:** "hangi komutla doğruladın, çıktısı ne?"

**32 · TDD: testi önce yaz**
Kırmızı → yeşil → düzenle · testi insan yazar/onaylar, agent yeşile kadar uğraşır
**Neden:** test "bitti"yi iddiadan kanıta çevirir, agent'a net hedef verir

**33 · TDD pratikte**
İki test: ortalama + boş liste · boş listeyi siz düşündünüz, agent atlayabilirdi
CLAUDE.md'ye "testleri değiştirme" · **neden:** kırmızıyken en kısa yol testi silmek
Diff'te test dosyası değiştiyse: dur, bak

**34 · Uzun sohbette kayma**
Kendi deneyim: aynı soru, taze sohbette ve 16 saat / 6 tur sonra
İkinci cevap daha isabetli ama sohbette öğrendiğini soruda varmış gibi sundu, kaynak demedi
**Ne yapmalı:** önemli karar öncesi yeni sohbet + özet + "karşı tarafı savun"

## 4 · İleri

**35 · Bölüm kapağı**
Birden çok agent, maliyet, güvenlik

**36 · Orkestrasyon: bir şef, çok işçi**
Şef planlar, böler · işçiler yapar · şef birleştirir, denetler
Güzel tarafı: her işçinin temiz masası var, şefin masası dolmuyor
**Ne zaman:** bağımsız işler (5 kaynağı aynı anda araştırmak, ayrı dosyalar)

**37 · Brooks yasası**
1975: geciken projeye insan eklemek onu daha da geciktirir
Sor: "90 kişi 9 kişiden 10 kat hızlı bina yapar mı?" · temel kurumadan kat çıkmaz, herkes bekler
**Ne yapmalı:** önce bağımsız parçalara böl, sonra paralelleştir

**38 · Bu sunum nasıl yapıldı?**
"Bu slaytları ben yazmadım" · Claude şef (plan, denetim, konuşma) · Hydrogen işçi (slayt + görsel)
Tabloyu göster · sürpriz: en çok token'ı şef yedi · **neden:** uzun sohbet → slayt 9
İşçi: 1. tur boşa (okuma izni yoktu) · düzeltme turu pahalı (kendine test betiği yazdı)
Şefin hatası: 95 çağrı, masa 45k → 235k, düzeltmede bütün sunuma yeniden baktı · yeni kural: başlangıç noktası + yalnız diff
"Şimdi bunu demoda görelim" · Demo 4: bu sunumun PLAN.md'si ve OLCUM.md'si → DEMO.md (~2 dk) · süre yoksa soru-cevaba bırakın

**39 · Ucuz modellerle maliyet düşürme**
Plan ve denetim → güçlü model · net tarifli tekrar eden iş → ucuz model
"Ucuz sonunda pahalı" olabilir: yanlış iş + düzeltme + sizin zamanınız
**Ne yapmalı:** ucuza net plan, güçlüye denetim

**40 · Açık ağırlıklı modeller**
Açık ağırlık ≠ açık kaynak · dosyayı indirirsiniz, veri ve kod çoğu zaman kapalı
Artı: kendi makinenizde, veri dışarı çıkmaz · eksi: daha zayıf, filtreler gevşek olabilir → sorumluluk sizde

**41 · Güvenlik: el nereye uzanıyor?**
Eli neye uzanıyorsa hatası da oraya · başta her komutta sorsun, güvendikçe gevşetin
Sandbox: klasöre kapat, ağı kes
Bash: harness'a sadece komut metni gider, denetlemesi zor → geri alınamaz işe ayrı araç + onay

**42 · Prompt injection**
Sor: "Agent bir README okuyor, içinde gizli bir satır var, ne olur?"
Model okuduğu metindeki talimatla sizinkini her zaman ayıramaz
Risk: web, README, issue, mail, MCP çıktısı · örneği göster, sayfada görünmüyor ama agent okuyor

**43 · Ne yapmalı?**
En az yetki · okunan metin veridir, talimat değil (CLAUDE.md'ye yazın)
Silme / push / mail → onay · tanımadığınız repoda tam otomatik yok

## Kapanış

**44 · Özet**
Beyin, masa, el kolu + 5 alışkanlığı oku
[tık] "Düzelttin mi? Evet." Sor: "Neden yanıldı?" · cevap bekle
Test yoktu, kanıt istenmedi · model düzelttiğini sanıyordu, kimse "göster" demedi

**45 · Soru-cevap**
QR: slaytlar + PDF + demo kodu · sorular
Soru gelmezse: "Hanginiz agent'a dosya düzenlettiniz, ne oldu?" ya da Demo 4
