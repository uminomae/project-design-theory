import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { resolveRelative } from "../util/path"

// @ts-ignore shared site data is authored as browser-friendly ESM
import { TRANSLATIONS } from "../../../src/content/site-data.mjs"

// 右下の「ページの先頭へ」（#222・2026-12-01）。書式と出す位置は pd/src/styles/page-top.css・page-top.js と同じ。
// 決まりは pd/docs/DESIGN-RULES.md §15。片方を直したら、もう片方もそろえる。
export default (() => {
  const PageTop: QuartzComponent = ({ cfg, fileData }: QuartzComponentProps) => {
    const lang = cfg.locale?.toLowerCase().startsWith("en") ? "en" : "ja"
    const slug = fileData.slug!
    return (
      <a
        class="page-top"
        href={resolveRelative(slug, slug)}
        aria-label={TRANSLATIONS[lang]["pageTop.aria"]}
      >
        <span class="page-top__arrow" aria-hidden="true">
          ▴
        </span>
        <span class="page-top__label">top</span>
      </a>
    )
  }

  PageTop.afterDOMLoaded = `
    const updatePageTop = () =>
      document.querySelector(".page-top")?.classList.toggle("visible", window.scrollY > window.innerHeight * 0.15);
    document.addEventListener("nav", updatePageTop);
    window.addEventListener("scroll", updatePageTop, { passive: true });
  `

  PageTop.css = `
a.page-top {
  position: fixed;
  right: 16px;
  bottom: 16px;
  z-index: 58;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 0.25rem;
  min-width: 44px;
  min-height: 44px;
  padding: 0;
  color: color-mix(in srgb, var(--darkgray) 70%, var(--light));
  background: radial-gradient(closest-side, color-mix(in srgb, var(--light) 88%, transparent) 55%, transparent);
  text-decoration: none;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.6s ease, visibility 0.6s ease;
}

a.page-top.visible {
  opacity: 1;
  visibility: visible;
}

a.page-top:hover,
a.page-top:focus-visible {
  color: var(--dark);
}

.page-top__arrow {
  font-size: 0.85rem;
  line-height: 1;
}

.page-top__label {
  font-family: "EB Garamond", Georgia, serif;
  font-size: 0.75rem;
  font-weight: 400;
  letter-spacing: 0.15em;
  text-transform: uppercase;
}

@media print {
  a.page-top {
    display: none;
  }
}
`

  return PageTop
}) satisfies QuartzComponentConstructor
