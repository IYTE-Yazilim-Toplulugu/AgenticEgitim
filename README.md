# Agentic AI: Chat'ten Agent'a

IYTE Yazılım Topluluğu Agentic AI eğitimi (10 Aralık 2026, ~120 dk): token, context, harness; Claude Code, `CLAUDE.md`, skills, MCP, hooks; agent'la nasıl konuşulur, TDD; orkestrasyon, ucuz/açık modeller, güvenlik.

Hazırlayan ve anlatan: [Efe Tamtürk](https://github.com/DrHalley)

## Slaytlar

- 📄 **[PDF olarak indir](Agentic-AI-Egitimi.pdf)**
- 🖥️ **[Tarayıcıda, animasyonlu](https://iyte-yazilim-toplulugu.github.io/AgenticEgitim/)** (ok tuşlarıyla ilerle)

## Demo: TDD ile agent

[`demo/ortalama`](demo/ortalama): içinde bilerek iki hata bırakılmış küçük bir fonksiyon ve iki kırmızı test. Kurulum: yalnız Node.js.

```bash
cd demo/ortalama
npm test          # iki test kırmızı
```

Kendi agent'ınla dene: *"Testler kırmızı. Kodu düzelt, testleri çalıştırarak doğrula."* Sonra `git diff` ile bak: test dosyası değişmemiş olmalı (bkz. [`demo/ortalama/CLAUDE.md`](demo/ortalama/CLAUDE.md)).

## Bu sunum nasıl yapıldı?

Sunumun kendisi bir orkestrasyon örneği: Claude (şef) planı yazdı ve denetledi, Gemini 4 Hydrogen (ucuz işçi) slaytları yazdı ve görselleri çizdi. Token ve tur sayıları: [`OLCUM.md`](OLCUM.md).

## Kaynaklar

- Microsoft, *Freehand: The Bitter Lesson Comes to Agent Harnesses* (arXiv 2612.02442, 1 Ara 2026): <https://arxiv.org/abs/2612.02442>
- Lance Martin, *Unhobbling agent harnesses* (8 Ara 2026): <https://claude.dev/blog/unhobbling-agent-harnesses/>
- Lance Martin, *Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence* (2 Nis 2026): <https://claude.com/blog/harnessing-claudes-intelligence>
- Fred Brooks, *The Mythical Man-Month* (1975)

## Yerelde çalıştırma

```bash
npm install
npm run slaytlar       # tarayıcıda aç
npm run slaytlar:pdf   # Agentic-AI-Egitimi.pdf üret
```
