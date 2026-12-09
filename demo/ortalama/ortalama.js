// Not ortalaması. İçinde bilerek bırakılmış iki hata var (demo için).
export function ortalama(notlar) {
  let toplam = 0;
  for (let i = 1; i < notlar.length; i++) {
    toplam += notlar[i];
  }
  return toplam / notlar.length;
}
