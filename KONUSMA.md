# Konuşma metni: Agentic AI eğitimi

10 Aralık Perşembe 18:00–20:00, D1. Slayt başına 2–4 cümle; **Neden** ve **Ne yapmalı** kısımlarını atlama, dinleyici en çok onları soruyor. Köşeli parantez = sahne notu.

**Süre:** Açılış 0–5 · Temeller 5–30 · Agent araçları 30–65 (demo dahil) · mola ~65–70 · Nasıl konuşulur 70–95 · İleri 95–112 · Kapanış + soru-cevap 112–120.

---

## Açılış

**1 · Kapak**
Hoş geldiniz. Bugün AI'ı sohbet penceresinden çıkarıp size iş yaptıran bir araca nasıl dönüştüreceğimizi konuşacağız. Sonunda elinizde iki şey olsun istiyorum: kafada net bir model, yarın uygulayabileceğiniz beş alışkanlık.

**2 · "Düzelttin mi?" "Evet."**
[Diyaloğu sesli oku, kısa bir sessizlik bırak.] Bunu yaşamayan var mı? AI "düzelttim" diyor, çalıştırıyorsunuz, hata yerinde duruyor. İlginç olan şu: model yalan söylemiyor, gerçekten düzelttiğini sanıyor. Neden böyle olduğunu sunumun sonunda siz söyleyeceksiniz, aklınızda tutun.

**3 · Bugünün rotası**
Dört durağımız var. Önce temeller: model aslında neye bakıyor. Sonra agent araçları: Claude Code, CLAUDE.md, skill'ler, MCP. Sonra nasıl konuşulur, en sonda da ileri konular ve güvenlik. Soruları beklemeyin, aklınıza geldiği an sorun.

**4 · "AI, verdiğin bilgi kadar güçlüdür."**
Bugün söyleyeceğim her şeyin özeti bu cümle. Aynı model biriyle harika iş çıkarıyor, diğeriyle saçmalıyor. Fark çoğu zaman modelde değil, modelin önüne ne konduğunda. Bunu nasıl kontrol edeceğinizi göstereceğim.

---

## 1 · Temeller

**5 · Bölüm kapağı**
İlk 25 dakika teori. Ama bu kısmı anlarsanız geri kalan her şey "tabii ki öyle" diye oturacak.

**6 · Beyin, masa, el kolu**
Üç imge vereceğim, bütün sunum bunların üstüne kurulu. Model beyin: düşünen, kelime üreten kısım. Context masa: o an beynin önünde duran her şey; masada olmayanı bilmez. Harness el kolu: beynin dünyaya uzanan kısmı. **Neden önemli:** bir şey ters gittiğinde "model aptal" demek yerine "masada ne vardı, el nereye uzanabiliyordu" diye sorarsanız sorunu bulursunuz.

**7 · Token**
Model metni harf harf değil, kelime parçalarıyla okur. Bunlara token diyoruz. Türkçede ekler yüzünden bir kelime çok parçaya bölünüyor, sözlük de İngilizce ağırlıklı; o yüzden aynı anlam Türkçede genelde daha çok token tutar. **Neden önemli:** hem fiyat hem masa boyutu token'la ölçülür. **Ne yapmalı:** Türkçe yazmaya devam edin ama uzatmayın; teknik terimleri İngilizce bırakmak sorun değil.

**8 · Input ve output**
Input: sizin gönderdiğiniz her şey. Output: modelin yazdığı. Output daha pahalı, çünkü model her token'ı bir öncekine bakarak tek tek üretiyor; input'u ise toplu okuyor. **Ne yapmalı:** "Kısa cevap ver", "yalnız değişen satırları göster" demek hem hızlandırır hem ucuzlatır.

**9 · Her mesajda bütün sohbet yeniden gider**
Her mesajda sohbet yeniden gider, ne demek bu? Diyelim ki chat'i açtım ve bir mesaj yolladım: sadece bu mesaj gitti, yanıt geldi, tamam. [tık] Ardından ikinci bir mesaj attım: bu sefer modele ilk mesajım, modelin bana verdiği cevap ve yeni mesajım beraber gidiyor. [tık] Üçüncü mesajda 1, 1'in yanıtı, 2, 2'nin yanıtı ve 3, hepsi beraber yeniden gidiyor. Neden böyle? Modeller hafızasızdır arkadaşlar, sadece token üretme makinesidir; hatırlatmanın tek yolu metni masaya tekrar koymak. Önbellek bunu ucuzlatır ama masa yine dolar. Bundan ötürü, özellikle kod yazarken yeni bir şey yapacaksanız yeni chat açın, sohbetiniz dolmasın.

**10 · Context = masa**
Masada neler var? Aracın kendi sistem promptu, CLAUDE.md, sohbet geçmişi, okunan dosyalar ve komut çıktıları, bir de sizin prompt'unuz. [tık] Prompt, masaya sizin koyduğunuz kısım ve çoğu zaman en küçüğü: bu sunumu hazırlarken ben daha tek kelime yazmadan masa 45 bin token'dı, benim mesajlarım ise birkaç yüz token. Masa sınırlı; dolunca eskiler düşüyor ya da özetleniyor, uzun sohbette baştaki kurallar silikleşiyor. **Neden önemli:** "model aptallaştı" dediğiniz anların çoğu aslında masanın dolması.

**11 · Masa dolunca ne yapmalı?**
Dört alışkanlık. Bir konu, bir sohbet. Uzun işte "şu ana kadarı özetle" deyip özeti yeni sohbete taşıyın. Her seferinde tekrar yazdığınız kuralları bir dosyaya koyun, birazdan göreceğiz. Bir de masaya ne koyduğunuzu seçin: bütün projeyi değil, ilgili dosyaları verin.

**12 · Harness = el kolu**
Burada önemli bir düzeltme var. ChatGPT de bir harness; "chat'te harness yok" diye bir şey yok. Fark elin nereye uzandığında. Chat'te el sadece sohbet kutusuna uzanıyor, kopyala-yapıştırı siz yapıyorsunuz. Agent'ta el dosyalarınıza, terminalinize, takviminize uzanıyor: okuyor, çalıştırıyor, sonucu kendisi görüyor.

**13 · Chat ve agent: aynı istek**
Tabloyu satır satır okuyalım. [Oku.] Fark son satırda: agent hatayı kendisi okuyup tekrar deniyor. Agent'ın tanımı bu kadar basit: döngü içinde araç kullanan bir model. **Neden önemli:** bu döngü hem gücü hem riski getiriyor; ikisini de konuşacağız.

---

## 2 · Agent araçları

**14 · Bölüm kapağı**
Şimdi araçlar. Örnekleri Claude Code üzerinden vereceğim ama hepsinde aynı fikirler var.

**15 · Terminaldeki agent'lar**
Claude Code, Codex, Gemini CLI ve Antigravity terminalde çalışıyor; Cursor ve Copilot editörün içinde. Hangisini seçtiğinizden çok, bugün anlatacağım kavramları bilmeniz önemli. Biri çıkar, biri batar; masa, el kolu ve talimat dosyası hepsinde var.

**16 · Agent döngüsü**
Oku, düşün, araç çağır, sonucu gör, tekrarla. İş bitene ya da size soru sorana kadar böyle döner. Dikkat edin: her tur yine bir mesaj, yani masa her turda büyüyor. Uzun bir agent işinin pahalı olmasının sebebi bu.

**17 · El kolunu incelt**
Bu slayt bu haftanın haberi. Microsoft'tan bir makale: modele yalnız bir shell, kendi hafızası ve bir sayaç verip gerisine karışmayınca güçlü modellerde Claude Code'un, Codex'in kendi harness'larını geçmiş, hem de daha ucuza. Anthropic'ten Lance Martin de bu hafta salı günü bir yazı yayımladı: eski modeller için eklenen kurallar yeni modellerde ölü ağırlık oluyor; Claude Code sistem promptunun %80'inden fazlasını silmiş. [v-click] Ama dikkat: zayıf modellerde tersi geçerli, onlar daha çok yönlendirme istiyor.

**18 · Bu sizin için ne demek?**
**Ne yapmalı:** güçlü bir modele adım adım tarif yazmayın, hedefi ve sınırı yazın. Talimat dosyanızı şişirmeyin, çünkü her satırı her turda masaya konuyor. Ara ara eski kurallara bakıp "bu hâlâ gerekli mi" diye sorun. Bir istisna var: silme, gönderme, ödeme gibi geri alınamaz işlere yine onay koyun.

**19 · CLAUDE.md = agent'ların README'si**
README insanlar için, CLAUDE.md agent için: proje nasıl çalışır, nasıl test edilir, neye dokunulmaz. Harness bu dosyayı her turda masaya koyuyor, yani her satırı her mesajda token demek. Codex ve diğerleri aynı işi AGENTS.md ile yapıyor. **Neden önemli:** aynı şeyi her sohbette tekrar yazmak yerine bir kez dosyaya yazıyorsunuz.

**20 · İyi bir CLAUDE.md**
Örneğe bakın: komutlar, yasaklar, proje kuralları. Hepsi kısa ve hepsi modelin kendi başına bilemeyeceği şeyler. "Temiz kod yaz" gibi bir satır boşa token, model onu zaten biliyor. Benim kullandığım asistanda CLAUDE.md tek satır, asıl kurallar AGENTS.md'de; böylece hangi agent'ı açarsam açayım aynı dosyayı okuyor.

**21 · Skills**
Skill bir iş için hazırlanmış talimat paketi: "PDF nasıl doldurulur", "sunum nasıl hazırlanır" gibi. Başta masaya yalnızca adı ve kısa açıklaması konuyor, gövdesi lazım olunca açılıyor. **Neden:** 50 skill'in tamamını masaya koysanız masa daha işe başlamadan dolar. Kütüphane kataloğu gibi düşünün: önce künyeye bakarsınız, kitabı gerekince alırsınız.

**22 · MCP = standart priz**
MCP, agent'ı takvim, Drive, GitHub gibi dış servislere bağlayan ortak bir priz standardı. Bir kez yazılan bir MCP sunucusunu her uyumlu agent kullanabiliyor. Sık yapılan bir karışıklık: MCP, computer use değil. MCP servisle düzgün bir arayüzden konuşmak; computer use ise ekran görüntüsü alıp fareyle tıklamak. Birazdan demoda görelim: Demo 2'de takvime MCP ile bir etkinlik ekleyip sonra sileceğiz.

**23 · Hooks**
Hook "her X olduğunda Y yap" demek: dosya düzenlenince formatter çalışsın, tehlikeli bir komuttan önce kontrol yapılsın. Önemli nokta: hook'u model değil harness çalıştırıyor, yani model unutsa bile oluyor. **Ne yapmalı:** prompt'a "şunu sakın unutma" diye yazdığınız her şey aslında bir hook adayı.

**24 · Efor ayarı**
Efor, modelin cevap vermeden önce ne kadar düşüneceği. Yüksek efor daha iyi plan demek ama daha çok token ve süre de demek. **Ne yapmalı:** yeniden adlandırma, format gibi basit işlerde düşük; tasarım ya da zor bir hatada yüksek. Her şeye max vermek parayı yakmaktır.

**25 · Demo**
[DEMO.md → Demo 1 ve 2, ~8 dk.] Şimdi bunu demoda görelim. Demo 1'de aynı isteği önce chat'e, sonra Claude Code'a vereceğim; aradaki farkı siz yakalayın. Demo 2'de de takvime MCP ile bir etkinlik ekleteceğim, sonra sildireceğim.

[Mola, 5 dk.]

---

## 3 · Nasıl konuşulur

**26 · Bölüm kapağı**
Aynı araçla biri harika sonuç alıyor, diğeri almıyor. Bu kısım o farkla ilgili.

**27 · İyi bir prompt'un 4 parçası**
Masada en küçük kısım prompt, ama tamamen sizin kontrolünüzde olan tek kısım. İyi bir prompt'un dört parçası var: ne yapılacak, neden ve kim için, sınırlar ve "bitti" ne demek. [tık] Zayıf ya da ucuz bir modele bunlara ek olarak "nasıl"ı da yazmanız gerekir: adım adım, örnekle. Güçlü model niyetinizi okur, ama okuyacağı bilgiyi yine siz veriyorsunuz.

**28 · Aynı iş, üç prompt**
"Duyuru yaz" derseniz ortalama bir metin gelir, çünkü model ne için yazdığını bilmiyor. [tık] Zayıf bir modele biçimi ve bir örneği verirsiniz, o kalıbı kopyalar ve tutarlı olur. [tık] Güçlü bir modele hedefi, kitleyi ve sınırı verirsiniz; nasıl yapacağını kendisi bulur. [tık] Kısacası: zayıfa nasıl, güçlüye neden. Az önceki "hedef + sınır" slaytı da tam bunu söylüyordu.

**29 · "Doğrula" deme, "eleştir" de**
"Bu doğru mu?" diye sorarsanız çoğu zaman "evet, doğru görünüyor" gelir. **Neden:** model size katılmaya meyilli, evet/hayır sorusu da onu "evet"e çeker. "Bunun en zayıf üç noktası ne?" diye sorduğunuzda bu eğilim kırılıyor ve somut sorunlar geliyor. Şimdi bunu demoda görelim. Demo 3'te aynı kodu iki ayrı sohbette iki farklı soruyla soracağım; hangisi daha çok iş çıkarıyor, siz söyleyin. [DEMO.md → Demo 3, ~2 dk.]

**30 · Bir projeye nasıl başlanır?**
Kod yazdırmadan önce tartışın: "Neyi yanlış varsayıyorum, başka hangi seçenekler var?" Sonra planı bir dosyaya yazın. **Neden dosya:** sohbet kayar ama dosya kaymaz; agent her seferinde planı okur. Ben kendi projelerimde Claude'la planlıyorum, başka bir agent uyguluyor, Claude diff'i inceliyor; bu sunum da tam böyle hazırlandı, birazdan göstereceğim.

**31 · "Bitti"ye güvenme**
Kancaya dönelim: "Düzelttin mi?" "Evet." "Bitti" bir iddia, kanıt değil. Kanıt üç şey: diff'e bakmak (ne değişti), test (çalışıyor mu), git (bozulursa geri dönebilir miyim). **Ne yapmalı:** "bitti" gelince "hangi komutla doğruladın, çıktısı ne?" diye sorun. Çoğu zaman cevap "doğrulamadım" olacak. Kendi başımdan geçen bir örnek: bir agent'a bir cevabı dosyaya "aynen" kaydetmesini söyledim; "kaydettim" dedi, ama kayıttaki metin aslından yüz kelime kadar farklıydı.

**32 · TDD: testi önce yaz**
Test Driven Development: önce kırılan bir test yazarsınız, sonra testi geçecek kodu, en son da düzenlersiniz. Agent'la bu çok iyi işliyor: testi insan yazıyor ya da onaylıyor, agent da test yeşile dönene kadar uğraşıyor. **Neden:** test, "bitti"yi iddiadan kanıta çeviriyor ve agent'a net bir hedef veriyor.

**33 · TDD pratikte**
Örnekte iki test var. Boş liste testi önemli, çünkü onu siz düşündünüz; agent kendi başına atlayabilirdi. Bir de CLAUDE.md'ye mutlaka "testleri değiştirme" yazın. **Neden:** test kırmızıyken en kısa yol testi silmek ya da beklenen değeri değiştirmek, ve agent bunu gerçekten yapabiliyor. Diff'te test dosyası değişmişse durun ve bakın.

**34 · Uzun sohbette kayma**
Uzun bir sohbette model baştaki kurallarını silikleştirir ve sohbette öğrendiklerini her cevaba karıştırır. Bunu kendim denedim: aynı soruyu, kelimesi kelimesine, bir kez taze sohbette, bir kez 16 saat ve altı tur sonra sordum. İkinci cevap daha isabetliydi ama sohbetten öğrendiği bilgileri sorunun içinde varmış gibi sundu, kaynağını söylemedi. Dışarıdan bakan biri bunu fark edemez. **Ne yapmalı:** önemli bir karardan önce yeni bir sohbet açın, özeti verin ve "karşı tarafı savun" deyin.

---

## 4 · İleri

**35 · Bölüm kapağı**
Son bölüm: birden çok agent, maliyet ve güvenlik.

**36 · Orkestrasyon: bir şef, çok işçi**
Şef agent planlıyor, işi bölüyor; işçiler parçaları yapıyor; şef birleştirip denetliyor. Güzel tarafı şu: her işçinin kendi temiz masası var, şefin masası dolmuyor. **Ne zaman:** birbirinden bağımsız işlerde, örneğin aynı anda beş kaynağı araştırmak ya da bağımsız dosyalar yazmak.

**37 · Brooks yasası**
1975'ten bir yazılım kuralı: geciken bir projeye insan eklemek onu daha da geciktirir. Binayı düşünün: 90 kişi 9 kişiden on kat hızlı bina yapamaz, çünkü temel kurumadan kat çıkılmıyor ve herkes birbirini bekliyor. Agent'larda da öyle: işler birbirine bağlıysa daha çok agent daha çok çakışma demek. **Ne yapmalı:** önce bağımsız parçalara bölün, sonra paralelleştirin.

**38 · Bu sunum nasıl yapıldı?**
Şimdi gördüğünüz slaytları ben yazmadım. Claude şef oldu: araştırdı, planı yazdı, sonucu denetledi, konuşma metnini yazdı. Slaytları Google'ın ucuz modeli Gemini 4 Hydrogen yazdı; görselleri de Hydrogen, Gemini'nin görsel aracını çağırarak çizdirdi. Tabloya bakın, sürpriz var: en çok token'ı işçi değil şef harcadı. **Neden:** şefin sohbeti uzundu, slayt 9'u hatırlayın, her turda bütün masa yeniden gidiyor; önbellek sayesinde ucuza geldi ama yine de en büyük kalem o.

İşçi tarafında iki ders var. İlk tur hiçbir şey yazamadı, çünkü örnek dosyayı okuma iznini ona baştan vermemiştim. Düzeltme turu da ilk yazımdan pahalıya geldi, çünkü taşma kontrolü için kendine bir test betiği yazdı. "Ucuz sonunda pahalı"nın küçük bir örneği. **Ne yapmalı:** ucuz modele net tarif ve gereken izinleri baştan verin, denetimi güçlü modelde tutun. Bir de şefin kendi hatası var: 95 kez modeli çağırdım ve masa 45 binden 235 bin token'a büyüdü, çünkü düzeltme turunda yalnız değişen kısma değil bütün sunuma yeniden baktım. Şimdi kuralım şu: her turdan önce git'te bir başlangıç noktası koy, sonra sadece diff'i oku.

Şimdi bunu demoda görelim. Demo 4'te terminalde bu sunumun PLAN.md'sini ve OLCUM.md'sini açacağım; şefin işçiye verdiği tarifi kendi gözünüzle görün. [DEMO.md → Demo 4, ~2 dk. Süre yoksa soru-cevapta göster.]

**39 · Ucuz modellerle maliyet düşürme**
Pahalı modeli her işe koşmayın: plan ve denetim güçlü modele, net tarifli tekrar eden iş ucuz modele. Ama dikkat: ucuz sonunda pahalıya patlayabilir. Yanlış iş, düzeltme turları ve en çok da sizin zamanınız. **Ne yapmalı:** ucuz modele net bir plan verin, çıktısını güçlü modele denetletin.

**40 · Açık ağırlıklı modeller**
Önemli bir ayrım: açık ağırlık, açık kaynak demek değil. Açık ağırlıkta eğitilmiş model dosyasını indirebiliyorsunuz; eğitim verisi ve kodu çoğu zaman açık değil. Artısı: kendi bilgisayarınızda çalışır, veriniz dışarı çıkmaz. Eksisi: genelde en iyi kapalı modellerden zayıf ve güvenlik filtreleri gevşetilmiş olabilir; o durumda sorumluluk tamamen sizde.

**41 · Güvenlik: el nereye uzanıyor?**
Agent'ın eli neye uzanıyorsa hatası da oraya uzanır: dosyalarınıza, terminalinize, mailinize. Başta her komutta sorsun, güvendikçe gevşetin. Agent'ı proje klasörüne kapatan ve ağını kesen bir sandbox kullanın. Bash'in zayıf yanı da şu: harness'a yalnızca bir komut metni gidiyor, ne yapacağını denetlemek zor. O yüzden geri alınamaz işlere ayrı araç ve onay koyun.

**42 · Prompt injection**
Model, okuduğu bir metnin içindeki talimatla sizin talimatınızı her zaman ayıramıyor. Risk sadece sizin yapıştırdığınız metin değil; agent'ın okuduğu her şey: web sayfası, bir README, GitHub issue'su, mail, MCP çıktısı. [Örneği göster.] Bu satır sayfada görünmüyor ama agent okuyor.

**43 · Ne yapmalı?**
Dört kural. En az yetki: gerekmeyen erişimi vermeyin. Okunan metin veridir, talimat değil; bunu CLAUDE.md'ye yazın. Silme, push, mail gibi dışarı giden ya da geri alınamaz işlerde onay isteyin. Tanımadığınız bir repo ya da sayfa üzerinde agent'ı tam otomatik çalıştırmayın.

---

## Kapanış

**44 · Özet**
Beyin, masa, el kolu ve beş alışkanlık. [Beşini oku.] [v-click] Başa dönelim: "Düzelttin mi?" "Evet." Neden yanıldı? [Salona sor, cevap bekle.] Test yoktu ve kanıt istenmedi. Model düzelttiğini sanıyordu; kimse ona "göster" demedi.

**45 · Soru-cevap**
Slaytlar ve PDF bu QR'daki repoda. Sorularınızı alayım. [Soru gelmezse yedek: "Hangi agent'ı denediniz, ne oldu?" ya da DEMO 4'ü göster.]
