// home-words-entry.js — HOME の章「言葉から探す」の入口（2026-12-27）。図の部品は重いので、章に近づくまで読まない。

/** HOME から呼ぶ。章に近づいてから、図の部品と JSON を読む */
export function bindHomeWords(place) {
  if (!place) return () => {};
  let speak = null, lang = document.documentElement.lang;
  const watch = new IntersectionObserver((seen) => {
    if (!seen.some((e) => e.isIntersecting)) return;
    watch.disconnect();
    import('./home-words.js').then((m) => m.mountWords(place, lang)).then((f) => { speak = f; speak(lang); }).catch((error) => console.error(error));
  }, { rootMargin: '900px 0px' });
  watch.observe(place);
  return (next) => { lang = next; speak?.(next); };
}
