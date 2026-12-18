import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"

// @ts-ignore shared site data is authored as browser-friendly ESM
import { getMenuItems, TRANSLATIONS } from "../../../src/content/site-data.mjs"

type SupportedLang = "ja" | "en"
type MenuItem =
  | { type: "separator" }
  | { type: "label"; labelKey: string }
  | { type: "link"; href: string; labelKey: string; className?: string }

function getLang(locale?: string): SupportedLang {
  return locale?.toLowerCase().startsWith("ja") ? "ja" : "en"
}

function translate(key: string, lang: SupportedLang): string {
  return TRANSLATIONS[lang]?.[key] ?? TRANSLATIONS.ja[key] ?? key
}

export default (() => {
  const ProjectDesignTopNav: QuartzComponent = ({ cfg }: QuartzComponentProps) => {
    const lang = getLang(cfg.locale)
    const items = getMenuItems({ currentSite: "wiki", context: "wiki" }) as MenuItem[]

    return (
      <div class="pd-top-nav">
        <details class="pd-top-nav__details">
          {/* ☰ の丸。読み上げは「サイトメニュー」（サイトの頭の部品と同じ・DESIGN-RULES §17a・2026-12-18） */}
          <summary class="pd-top-nav__summary" aria-label={translate("controls.siteMenu", lang)}>
            <svg viewBox="0 0 20 20" aria-hidden="true" focusable="false">
              <path d="M3 5h14M3 10h14M3 15h14" />
            </svg>
          </summary>
          <nav class="pd-top-nav__menu" aria-label="Site menu">
            {items.map((item) => {
              if (item.type === "separator") {
                return <hr />
              }

              if (item.type === "label") {
                return <span class="pd-top-nav__label">{translate(item.labelKey, lang)}</span>
              }

              return (
                <a class={item.className} href={item.href}>
                  {translate(item.labelKey, lang)}
                </a>
              )
            })}
          </nav>
        </details>
      </div>
    )
  }

  // Menu の右に「Claude に質問する」を置く（このページについて聞く）。部品はサイトの pd/src/ask-page.js を、wiki の一つ上の根から読む（2026-12-14）
  ProjectDesignTopNav.afterDOMLoaded = `
    const mountAskPage = () => {
      const m = location.pathname.match(/^(.*\\/)wiki\\//);
      if (!m) return;
      import(m[1] + "src/ask-page.js").then((mod) => mod.mountAskPage()).catch(() => {});
    };
    document.addEventListener("nav", mountAskPage);
    document.addEventListener("click", (e) => {
      const details = document.querySelector(".pd-top-nav__details");
      if (!details || !details.open) return;
      if (!e.target.closest(".pd-top-nav__details")) {
        details.open = false;
      }
    });
  `

  ProjectDesignTopNav.css = `
.pd-top-nav {
  width: 100%;
}

.pd-top-nav__details {
  position: relative;
  display: inline-block;
}

.pd-top-nav__summary {
  list-style: none;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
  width: 46px;
  height: 44px;
  padding: 0;
  border: 1px solid color-mix(in srgb, var(--secondary) 18%, var(--lightgray));
  border-radius: 999px;
  background: color-mix(in srgb, var(--light) 92%, white 8%);
  box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
  color: var(--darkgray);
  cursor: pointer;
  font-family: var(--headerFont);
  font-size: 0.98rem;
  line-height: 1;
}

.pd-top-nav__summary::-webkit-details-marker {
  display: none;
}

.pd-top-nav__summary svg {
  width: 20px;
  height: 20px;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.6;
  stroke-linecap: round;
}

.pd-top-nav__summary:focus-visible {
  outline: 2px solid var(--secondary);
  outline-offset: 2px;
}

.pd-top-nav__menu {
  position: absolute;
  top: calc(100% + 0.65rem);
  left: 0;
  z-index: 20;
  display: flex;
  flex-direction: column;
  min-width: min(19rem, calc(100vw - 2rem));
  padding: 0.75rem 0;
  border: 1px solid color-mix(in srgb, var(--secondary) 14%, var(--lightgray));
  border-radius: 0.75rem;
  background: color-mix(in srgb, var(--light) 94%, white 6%);
  box-shadow: 0 18px 36px rgba(15, 23, 42, 0.12);
  backdrop-filter: blur(18px);
}

.pd-top-nav__menu a {
  display: block;
  padding: 0.58rem 1.1rem;
  color: var(--darkgray);
  background: transparent;
  font-weight: 500;
}

.pd-top-nav__menu a:hover {
  background: var(--highlight);
  color: var(--secondary);
}

.pd-top-nav__menu a.menu-current {
  color: var(--secondary);
}

.pd-top-nav__label {
  display: block;
  padding: 0.3rem 1.1rem 0.45rem;
  color: var(--gray);
  font-size: 0.74rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}

.pd-top-nav__menu hr {
  width: calc(100% - 2.2rem);
  margin: 0.45rem auto;
  border: none;
  border-top: 1px solid color-mix(in srgb, var(--lightgray) 70%, var(--secondary) 10%);
}

@media all and (max-width: 800px) {
  .pd-top-nav__menu {
    min-width: min(19rem, calc(100vw - 2rem));
  }
}
`

  return ProjectDesignTopNav
}) satisfies QuartzComponentConstructor
