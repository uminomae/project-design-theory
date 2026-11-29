// 選択プールは軽量シェーダーのみ（DESIGN-RULES §1「背景シェーダーの負荷上限」参照）。
// main2-webgpu（12ステップ体積レイマーチ×3Dノイズ）はフルスクリーン@dpr2 で
// フレーム落ちするためプールから除外（ファイルは保持）。
// main3-webgpu は 2026-07-05 pjdhiro 判断で復帰（重かったのは main2 の1本のみ）。
export const SHADER_PATHS = [
  "./shaders/main-webgpu.js",
  "./shaders/main3-webgpu.js",
  "./shaders/main4-webgpu.js",
];

export const KNOWLEDGE_ENTRIES = {
  "design-thinking": {
    mdPath: "content/knowledge/design-thinking-{lang}.md",
    pdfUrl: null,
    titleKey: "knowledge.designThinking.title",
  },
  trust: {
    mdPath: "content/knowledge/trust-{lang}.md",
    pdfUrl: null,
    titleKey: "knowledge.trust.title",
  },
  value: {
    mdPath: "content/knowledge/value-{lang}.md",
    pdfUrl: null,
    titleKey: "knowledge.value.title",
  },
};

const SITE_MENU_LINKS = [
  { siteId: "home", href: "/project-design-theory/", labelKey: "menu.home" },
  { siteId: "wiki", href: "/project-design-theory/wiki/", labelKey: "menu.wiki" },
  { siteId: "kesson", href: "/project-design-theory/ks/", labelKey: "menu.kesson" },
  { siteId: "creation", href: "/project-design-theory/cs/", labelKey: "menu.creation" },
  {
    siteId: "awareness",
    href: "/project-design-theory/as/",
    labelKey: "menu.awareness",
  },
  // 読む前の案内。Sites の意識とはの下（pjdhiro 2026-11-26「SITESじゃなかな。意識とは　の下。」）。
  // 2026-11-26 に、申し送りなどを道案内するページ「このサイトについて」へ張り替えた（pjdhiro「Menuは新設したガイドページにリンクして」）
  {
    siteId: "about",
    href: "/project-design-theory/reader/about.html",
    labelKey: "menu.about",
  },
  // Love駆動開発も Sites に（pjdhiro 2026-11-26「Love駆動開発呼びたいものβもSITESに入れて」）
  {
    siteId: "love-driven-dev",
    href: "/project-design-theory/reader/love-driven-dev.html",
    labelKey: "menu.loveDrivenDev",
  },
];

const KNOWLEDGE_MENU_KEYS = ["design-thinking", "trust", "value"];

// 読み物（pjdhiro 2026-11-13・違和感帳「menu にLove駆動開発と呼びたいものベータへのリンクを追加して」）。
// トップ・読み物・wiki のどのメニューにも出す
// 読み物の欄。Love駆動開発は 2026-11-26 に Sites へ移したので、今は空（空なら欄を出さない）
const READING_MENU_LINKS = [];

function readingMenuItems() {
  if (READING_MENU_LINKS.length === 0) return [];
  return [
    { type: "separator" },
    { type: "label", labelKey: "menu.readings" },
    ...READING_MENU_LINKS.map((item) => ({ type: "link", ...item })),
  ];
}

// ツール（対話して使うページ）。トップの「ツール」節と同じものをメニューにも出す
const TOOL_MENU_LINKS = [
  {
    href: "/project-design-theory/reader/stages-screener.html",
    labelKey: "menu.toolScreener",
  },
];

function toolMenuItems() {
  return [
    { type: "separator" },
    { type: "label", labelKey: "menu.tools" },
    ...TOOL_MENU_LINKS.map((item) => ({ type: "link", ...item })),
  ];
}

// NOTE: This menu data is also imported by Quartz for the wiki top nav.
// When changing labels, ordering, or destinations here, review the wiki side too.
export function getMenuItems({ currentSite = "home", context = "main" } = {}) {
  const siteLinks =
    context === "wiki"
      ? SITE_MENU_LINKS.map((item) => ({
          ...item,
          labelKey:
            item.siteId === "home" ? "menu.projectDesignHome" : item.labelKey,
        }))
      : SITE_MENU_LINKS;

  const items = [
    { type: "label", labelKey: "menu.sites" },
    ...siteLinks.map((item) => ({
      type: "link",
      href: item.href,
      labelKey: item.labelKey,
      className: item.siteId === currentSite ? "menu-current" : undefined,
    })),
    ...readingMenuItems(),
  ];

  if (context === "main") {
    items.push(
      { type: "separator" },
      { type: "label", labelKey: "menu.researchNotes" },
      ...KNOWLEDGE_MENU_KEYS.map((key) => ({
        type: "knowledge-link",
        key,
        href: `?knowledge=${key}`,
      })),
      ...toolMenuItems(),
      { type: "separator" },
      { type: "action", labelKey: "slides.trigger", modalOpen: "slides" },
    );
    return items;
  }

  // 読み物・ツールのページ（src/reader-menu.js）。サイト・読み物・ツールだけを出す
  if (context === "reader") {
    items.push(...toolMenuItems());
    return items;
  }

  return items;
}

export const MENU_ITEMS = getMenuItems({
  currentSite: "home",
  context: "main",
});

export const TRANSLATIONS = {
  ja: {
    "menu.toggle": "Menu",
    "menu.sites": "Sites",
    "menu.home": "HOME",
    "menu.projectDesignHome": "PROJECT DESIGN HOME",
    "menu.wiki": "WIKI",
    "menu.kesson": "欠損駆動思考",
    "menu.creation": "創造とは",
    "menu.awareness": "意識とは",
    "menu.researchNotes": "調査ノート",
    "menu.readings": "読み物",
    "menu.loveDrivenDev": "Love駆動開発と呼びたいもの β",
    "menu.handover": "Claude から LLM への申し送り",
    "menu.about": "このサイトについて",
    "menu.tools": "ツール",
    "menu.toolScreener": "ものの見方の広さスクリーナー",
    "controls.topBarAria": "サイト操作",
    "controls.languageAria": "言語切替",
    "hero.notice":
      "<a href=\"./reader/love-driven-dev.html\">Love駆動開発と呼びたい現象</a>を、これまで何度も経験してきました。<br>ここでいうプロジェクトは「やること（Doing）」だけでなく「起きていること（Being）」まで含む出来事です。",
    "search.label": "このサイトについて、Claude に質問する",
    "search.button": "聞く",
    "search.note": "ページを探す・言葉の意味を聞く・読む順を相談するなど。claude.ai のチャットが開き、Claude がこのサイトを読んで答えます（claude.ai のアカウントが要ります）。",
    "search.how.summary": "押すと何が起きるか",
    "search.how.body":
      "<p>このサイトの作り手を信じなくても、仕組みで決まっていること：</p><ul><li>このサイトは GitHub Pages の静的なページで、サーバーで動くプログラムを持てません。問いや答えを受け取る受け口がありません。</li><li>claude.ai は新しいタブで、このページとのつながりを切って開きます。ブラウザの決まりで、このページから claude.ai のタブの中身（Claude の答え・あなたのアカウント）は読めません。</li><li>いまの claude.ai は、問いを入力欄に入れるだけで、送るのはあなたです。送る前に全文を読み、直したり消したりできます。</li></ul><p>仕組みでは保証されないこと：</p><ul><li>問いの文面と、Claude が読みに行くページの中身は、このサイトの作り手が書いたものです。悪意のある作り手なら、Claude への指示を紛れ込ませることができます。送る前に問いを読み、答えをうのみにしないでください。</li><li>このページの script が何をするかは、<a href=\"https://github.com/uminomae/project-design-theory\">公開のソース</a>で確かめられます。HOME はアクセス数の計測に Google アナリティクスを使っています（問いの文は、このサイトの script からは送りません）。</li></ul>",
    "hero.aboutAria": "このサイトについて",
    "toc.title": "目次",
    "pageTop.aria": "ページの先頭へ",
    "toc.button": "☰ 目次",
    "toc.open": "目次を開く",
    "toc.close": "閉じる",
    "section.overview.label": "Overview",
    "section.overview.title": "プロジェクトデザインとは",
    "overview.p1":
      "プロジェクトの形と、その進め方そのものを、構想し、設計し、進めながら作り直していく営みです。ここでいうデザインは、見た目の形でなく、構想し、先々まで配慮する働きです。",
    "overview.flow.label": "思考のフロー",
    "overview.flow.s1": "構想する",
    "overview.flow.s2": "設計する",
    "overview.flow.s3": "進めながら作り直す",
    "overview.flow2.label": "経験のフロー（かもしれない）",
    "overview.flow2.s1": "Falling",
    "overview.flow2.s2": "Being",
    "overview.flow2.s3": "Doing",
    "overview.flow.cap": "二つは、同じ営みを別の向きから並べたものです。思考のフローで進めているあいだも、経験のフローは同じ時間に進んでいます。",
    "overview.more": "「<a href=\"./reader/susumekata.html\">プロジェクトデザイン概論</a>」では、この定義の説明に要るプロジェクト・プロジェクトマネジメント・計画・デザインの語を一旦定義し、そのあと、進め方そのものをデザインする見方を詳しく見ます。",
    "overview.p2":
      "定義・射程・領域で枠を決め、その中を、Doing（やること）・Being（起きていること）・Falling（引かれて起きてしまうこと）の三つを基底として整理します。",
    "overview.definition.title": "定義",
    "overview.definition.item1": "プロジェクトの構想・設計・実行",
    "overview.definition.item2": "実行・管理方法の構想・設計",
    "overview.scope.title": "射程",
    "overview.scope.body":
      "営利・非営利の事業を主たる適用対象とする（論証の射程）。研究、人生など、主体が目的を持って行為する営み一般へは、構造の類似を手がかりに広げて考える（論証ではなく試み）。",
    "overview.domain.title": "領域",
    "overview.domain.body":
      "コミュニケーション（情報処理＋感情処理）と環境適応（経営学など）",
    "section.doing.label": "Doing",
    "section.doing.title": "やること",
    "section.doing.body": "私には、やることが、こう見えています。経営学は、解くべき問題が見えたあとの進め方に、多くの知見を積んできました。私が足せるのは、その手前かもしれません。生き延びられるか（生存）と、つながっていられるか（信頼）の見込みと経験がずれたときに湧く欠けや違和感を、すぐに解かずに問いのまま持っておくと（欠損駆動思考）、そこから構想や計画が始まります。進め方そのものも、そうして進めながら構想し直せるのではないか、と思います。",
    "doing.principles.title": "行動原理",
    "doing.principles.item1": "多様な価値観を受容れる",
    "doing.principles.item2": "バランスを達成する",
    "doing.principles.item3": "状況に常に適応する",
    "doing.environment.title": "環境適応",
    "doing.environment.body":
      "「PMBOK第7版」等に基づく物質的条件の整理。本サイトでは前提知とし、非物質的条件へ焦点を当てます。",
    "doing.communication.title": "コミュニケーション",
    "doing.communication.body":
      "情報処理と感情処理。心の反応を通じて感じ取る感情の側面を中心に扱います。",
    "pill.kesson": "欠損駆動思考",
    "section.being.label": "Being",
    "section.being.title": "起きていること",
    "section.being.body":
      "私には、プロジェクトで起きていることが、こう見えています。波が立つ前の安定した海のような場に、差が生まれて波が立ち、異質なものが縁で出会ってぶつかり、渦としてひとつのまとまりが立ち上がり、束として新しい形が残ります。そう見えるのは、私が、生き延びられるか（生存）と、つながっていられるか（信頼）の二つの信号で世界を切り取っているからではないか、と思います。意識も、そうして切り取られた渦の一つかもしれません。",
    "pill.creationModel": "創造のモデル",
    "pill.awarenessModel": "意識とは",
    "section.direction.label": "Drivers",
    "section.direction.title": "プロジェクトの駆動源",
    "section.falling.label": "Falling (Becoming)",
    "section.falling.title": "引かれて起きてしまうこと",
    "section.falling.body":
      "意図してすること（Doing）でも、ただ起きていること（Being）でもなく、Love と呼びたい何かに引かれて、私という場所で起きてしまうこと。恋に落ちる（fall in love）、惚れる、のように、私は起きていることの外にいるのでなく、その内側にいると感じます。そして、なってしまうことと、なろうとすることが、見分けられるまま、一つの動きになっているように見えます。どちらも、中動と呼ばれる動きの面かもしれません。プロジェクトの駆動源は、ここにあるのではないかと思います。",
    "repo.loveDrivenDev": "Love駆動開発と呼びたいもの β",
    "repo.loveDrivenDevDesc":
      "何に駆られてプロジェクトを行うのか。人やプロジェクトを動かしているもの（駆動源）が何かを探す読み物",
    "section.questions.label": "Exploration log",
    "section.questions.title": "探索ログ",
    "section.questions.body":
      "プロジェクトデザイン論の途中で立った問いと、今の答えです。どれも読み物にして、調べながら更新しています。新しく置いたものから並べています。",
    "shelf.self": "私を見る",
    "shelf.number": "数と回転",
    "shelf.org": "経営と組織",
    "log.tagQ": "問い",
    "log.tagA": "今の答え",
    "log.modalTitle": "探索ログ",
    "log.more": "ほかの探索ログを開く（5 件）",
    "log.eulerUnfolded.q": "禅の円と単位円は、似ていないか。",
    "log.eulerUnfolded.a": "円の式なのに e が出てくる。四元数の側を基本に、平面と数直線をその下の段と見て並べ直すと、e は円の世界とまっすぐな座標のあいだの通訳に、オイラーの等式は二つの輪が重なる一点に見えてくる。",
    "log.eulerUnfolded.t": "オイラーの等式が、たたんだもの",
    "log.ftaAnalogy.q": "認知できる側だけで探して「答えが無い」と出る問いは、本当に答えが無いのか。",
    "log.ftaAnalogy.a": "答えが無いのでなく、探す軸が一本足りないのではないか。自己もいくつかが同じ資格で並んでいて、いま認知できるのはその一つではないか、と仮に置く。",
    "log.ftaAnalogy.t": "代数学の基本定理から、構造の類似を考える",
    "log.noRoadAhead.q": "時間は、未来へ向かうのか、未来がやってくるのか。",
    "log.noRoadAhead.a": "時間を見る基準は二つあり、どちらも正しいと私は見ています。どちらで見ているかが曖昧なまま話したり決めたりすることが、取り違えを生みやすいのではないか。",
    "log.noRoadAhead.t": "時間の向き - 僕の前に道はない",
    "log.juliaPotential.q": "起業家を駆るものは、ジュリア集合のような、神・愛・美のポテンシャルか。",
    "log.juliaPotential.a": "起業家の一歩の中で、自己と自己の掛け算のようなものが起きている、と見る。自己が一つでないなら、掛け合わさる自己達そのものが、まだ形になっていない可能性なのかもしれない。",
    "log.juliaPotential.t": "起業家の漸化式と、ジュリア集合",
    "log.peirceLove.q": "パースの創造的な愛は、Love と呼びたいものと、どこまで近いのか。",
    "log.peirceLove.a": "パースは 1893 年に、成長は愛からしか来ない、という説を、証明はできないと断ったうえで出した。その中で、考えが心に持たれる前から、その考えに引き寄せられる、と書いている。",
    "log.peirceLove.t": "パースの創造的な愛と、アブダクション",
    "log.gravityLove.q": "動かず、何もなく、自分からは見えないのに、周りのすべてを回す中心。愛は、それに似ていないか。",
    "log.gravityLove.a": "経営者の役割は意思決定だと私は見ているが、存在についての役割はまだ分からない。存在そのものが源で、経営者すらも愛のような中心に引き寄せられているのかもしれない。",
    "log.gravityLove.t": "愛は、重力に似ていないか",
    "log.threeSeven.q": "チームは 3 人がベスト、7 人が上限、という体感は、どこから来るのか。",
    "log.threeSeven.a": "ベストな人数は言えない。けれど、人数ごとに効き方が違うことは見えてくる。掛け算を回転の掛け算と読み、ある前提のもとで、閉じたまま成り立つ人数が 3 と 7 に絞られることを確かめている途中。",
    "log.threeSeven.t": "なぜ 3 と 7 だけが特別なのか",
    "log.waveVortex.q": "宇宙は「モノ」でできているか、「流れ」でできているか。",
    "log.waveVortex.a": "「宇宙は海の渦のような現象でできている」という直観を、物理学と思想史のどこまでが支えるかを、実証・解釈・推測に分けて確かめている。",
    "log.waveVortex.t": "波間の渦（創造とは）",
    "shelf.mind": "心の動き",
    "doing.sub.environment": "経営学",
    "doing.sub.abilities": "能力とは",
    "doing.sub.emotional": "感情処理",
    "being.sub.mathPhysics": "環境",
    "shelf.thinking": "思考とは",
    "shelf.love": "Love と駆動源",
    "shelf.translations": "原典を日本語で読む",
    "shelfItem.managementDrivers": "経営学の考え方は、どこまで効くか",
    "shelfItem.mintzbergSchools": "ミンツバーグの学派を、駆動源と創造の流れで見る",
    "shelfItem.nonakaComplement": "野中郁次郎の理想を目指すとき、どこに気をつけるか",
    "shelfItem.businessDesignSyllabus": "Love駆動開発は、事業構想の授業になるか",
    "shelfItem.cognitiveAbilities": "頭脳の能力とされてきたもの",
    "shelfItem.thinking": "思考とは",
    "shelfItem.reasoning": "推論とは",
    "shelfItem.analogy": "類推と、構造の類似を見抜く力",
    "shelfItem.intelligenceStructure": "知能は、どう分けられてきたか",
    "shelfItem.executiveFunctions": "実行機能と作業記憶",
    "shelfItem.unsupportedAbilityModels": "広く知られたが、測定で残らなかった分け方",
    "shelfItem.creativeThinking": "創造的思考とは",
    "shelfItem.decisionMaking": "意思決定とは",
    "shelfItem.softSkills": "ソフトスキル・非認知能力とは",
    "shelfItem.interpersonalAbilities": "人と関わる力",
    "shelfItem.thinkingDispositions": "思考を動かす構えと体力",
    "shelfItem.inseparableAbilities": "思考・心理・身体知が分けられないところ",
    "shelfItem.emergingAbilities": "新しく注目されている能力",
    "shelfItem.metacognition": "メタ認知とは",
    "shelfItem.capacityAfterAi": "AI の時代に、差になるスキルは何か",
    "shelfItem.developmentalStages": "精神の発達段階とは",
    "shelfItem.stagesDefense": "発達段階と心理的防衛機制",
    "shelfItem.intrinsicMotivation": "内発的動機とは",
    "shelfItem.defenseMechanisms": "心理的防衛機制とは",
    "shelfItem.anxiety": "不安とは",
    "shelfItem.personality": "性格とは",
    "shelfItem.forgivenessSalvation": "赦しと救いとは",
    "shelfItem.anshin": "安心とは",
    "shelfItem.negativeCapability": "ネガティブ・ケイパビリティとは",
    "shelfItem.selfRealization": "自己実現とは",
    "shelfItem.psychologicalWellBeing": "心理的ウェルビーイングとは",
    "shelfItem.kousou": "構想とは",
    "shelfItem.design": "デザインとは",
    "doing.sub.aiSociety": "AI 社会とは",
    "shelfItem.productionApparatus": "生産装置の変化",
    "shelfItem.comprehensionDebtTerm": "理解負債とは",
    "shelfItem.comprehensionDebt": "理解負債のようなものは、昔からあったのか",
    "shelfItem.empathy": "共感とは",
    "shelfItem.shikan": "止観とは",
    "shelfItem.toJames": "ジェームズに辿り着くまで",
    "shelfItem.breathFilter": "聞こえていなかった呼吸の音",
    "shelfItem.nondual": "不二（非二元）とは",
    "shelfItem.viaVulnerability": "脆弱性から、全体を知る",
    "shelfItem.complexPlane": "複素平面で考える",
    "shelfItem.rotationMultiplication": "回転の掛け算",
    "shelfItem.angleRotation": "三角関数から複素平面まで、回転を扱うための角度の話だった",
    "shelfItem.eulerFormula": "オイラーの式",
    "shelfItem.fundamentalTheoremOfAlgebra": "代数学の基本定理",
    "shelfItem.subtractionKinds": "いろんな引き算",
    "shelfItem.gravityWell": "重力の井戸とは",
    "shelfItem.einsteinRosenBridge": "つながっているのに、通れない橋",
    "shelfItem.lookingCloser": "細かく見ていくと、何が起きるか",
    "shelfItem.loveHistory": "Love とは、どう言われてきたか",
    "shelfItem.lifeDrivers": "人生の駆動源は、何として見られてきたか",
    "shelfItem.goodSelfDestruction": "良いの自滅",
    "shelfItem.beauty": "美とは",
    "shelfItem.peirceEvolutionaryLove": "パース「進化的な愛」（1893）",
    "shelfItem.peirceLawOfMind": "パース「心の法則」（1892）",
    "shelfItem.peirceGlassyEssence": "パース「人間のガラスのような本質」（1892）",
    "shelfItem.williamJamesSelf": "ウィリアム・ジェームズの「I と Me」を、原典で読む",
    "shelfItem.tMandeville": "マンデヴィル「ぶつぶつ言う蜂の巣」（『蜂の寓話』1714）",
    "shelfItem.tHamilton": "ハミルトン「無条件者の哲学について」（1829）",
    "shelfItem.tQuetelet": "ケトレー『確率論についての書簡』（1846）",
    "shelfItem.tHelmholtz": "ヘルムホルツ『力の保存について』（1847）",
    "shelfItem.tHerapath": "ヘラパス『数理物理学』（1847）",
    "shelfItem.tClausius1850": "クラウジウス「熱の動力について」（1850）",
    "shelfItem.tRankine": "ランキン「熱の力学的作用について」（1850）",
    "shelfItem.tHerschel": "ハーシェル「ケトレーの確率論」（1850）",
    "shelfItem.tKronig": "クレーニッヒ「気体の理論の大要」（1856）",
    "shelfItem.tClausius1857": "クラウジウス「熱と呼ぶ運動の種類について」（1857）",
    "shelfItem.tBuckle": "バックル『イギリス文明史』（1857）",
    "shelfItem.tDarwinWallace": "ダーウィンとウォレスのリンネ協会の論文（1858）",
    "shelfItem.tMansel": "マンセル『宗教的思考の限界』（1858）",
    "shelfItem.tMaxwell": "マクスウェル「気体の動力学的理論の例解」（1860）",
    "shelfItem.tDarwinSketch": "ダーウィン「歴史的概略」（『種の起源』第 3 版・1861）",
    "shelfItem.tDraper": "ドレイパー『ヨーロッパの知的発展の歴史』（1863）",
    "shelfItem.tJamesSr": "ジェイムズ（父）『実体と影』（1863）",
    "shelfItem.tKolliker": "ケリカー「ダーウィンの創造説について」（1864）",
    "shelfItem.tMill": "ミル『ハミルトン哲学の検討』（1865）",
    "shelfItem.tThomson": "トムソン「熱」（『ブリタニカ百科事典』第 9 版・1880）",
    "shelfItem.tNaegeli": "ネーゲリ『由来論の機械論的・生理学的理論』（1884）",
    "shelfItem.tNewcomb": "ニューカム『政治経済学原理』（1886）",
    "shelfItem.tWeismann": "ヴァイスマン「自然選択の理論における有性生殖の意味」（1886）",
    "shelfItem.tCarus": "ケーラス「パース氏の必然論への猛攻」（1892）",
    "shelfItem.psychologicalSafety": "<a href=\"./reader/psychological-safety.html\">心理的安全性とは</a>",
    "shelfItem.conjugateVector": "共役のベクトルを当てる力（🚧 工事中）",
    "shelfItem.lookingAtAbilities": "能力を見る",
    "section.tools.label": "Tools",
    "section.tools.title": "ツール",
    "section.tools.body":
      "自分で試して、自分のものの見方に気づくきっかけにするページです。",
    "section.aboutSite.label": 'About this site',
    "section.aboutSite.title": 'このサイトについて',
    "section.aboutSite.toc": "<p>このサイトの最終の目的は、プロジェクトデザイン論を作ることです。HOME は、その論の教科書のようなものの目次です。pjdhiro のやり方（Love駆動開発）は論が引く事例の一つで、創造とは・意識とは・欠損駆動思考の三つの探究は論が引く部品です（<a href=\"./reader/about.html#このサイトは何か\">このサイトは何か</a>）。</p><p>論はまだできあがる途中ですが、今の時点でも二つの使い方ができます。一つは、概説から独立ページへ、出典から原典へと辿って読む参考書としての使い方です。もう一つは、pjdhiro の見方と判断の基準を書いた設定と、それが引く辞書を、手元の AI に読み込ませる使い方です。読ませる手順とプロンプトの例は、<a href=\"./reader/about.html#論ができあがる途中での使い方\">論ができあがる途中での使い方</a>と<a href=\"./reader/about.html#ai-に読ませて使う\">AI に読ませて使う</a>にあります。</p><p>文章の多くは、pjdhiro が問いを出し、Claude（Anthropic の AI）が調べて書いたものです。pjdhiro がすべてを確かめているわけではありません。pjdhiro の判断と読めるのは、pjdhiro の言葉として引いた所と、規約に書いた見方と判定だけです（<a href=\"./reader/about.html#どう作っているか\">どう作っているか</a>）。</p><p>このサイトの文章には、一般的な見方を一つの面として残したまま、別の面を足している所がいくつもあります。その一覧は<a href=\"./reader/about.html#読む前に\">読む前に</a>から開けます。公的な基準でこのサイトを測った評価は、<a href=\"./reader/about.html#このサイトを外の物差しで測る\">このサイトを、外の物差しで測る</a>に工事中で置いています。プレゼン資料・Wiki・GitHub などの入口は<a href=\"./reader/about.html#全体を見渡す\">全体を見渡す</a>にあります。</p>",
    "section.aboutSite.link": 'このサイトについて',
    "section.references.label": "Influences",
    "section.references.title": "影響を受けた論",
    "section.references.body":
      "pjdhiro が影響を受けてきた論を分野ごとにまとめたページと、原典を日本語で読むページです。",
    "repo.refPsychology": "心理学",
    "repo.refPsychologyDesc":
      "精神分析と発達心理。学者の名前、主要な論の短い説明、pjdhiro の印象の順に紹介する",
    "repo.refManagement": "経営学",
    "repo.refManagementDesc":
      "戦略・ファイナンス・マーケティング・プロジェクトマネジメント・イノベーション・組織。読んだ版と、pjdhiro の印象の順に紹介する",
    "repo.screener": "ものの見方の広さスクリーナー",
    "repo.screenerDesc":
      "視座・メタ認知・インクルーシブ（包摂）の三つから、どこまでを含めて観ているかを 16 問×5 択で確かめる。6.0・6.5 の帯では、区別を残したまま切り離さずに見ているかも見る",
    "knowledge.designThinking.title": "デザイン思考とは",
    "knowledge.trust.title": "信頼とは",
    "knowledge.value.title": "価値とは",
    "modal.aboutTitle": "このサイトについて",
    "modal.close": "閉じる",
    "modal.knowledgeTitle": "調査ノート",
    "knowledge.pdf.pending": "PDF準備中",
    "knowledge.pdf.open": "PDFで読む",
    "howto.triggerLabel": "AIに読ませる",
    "howto.title": "このプロジェクトを AI に読ませる",
    "howto.steps.heading": "3ステップで始める",
    "howto.steps.1": "LLM（Claude.ai / ChatGPT / Gemini 等）を開く",
    "howto.steps.2": "下のプロンプトをコピーして貼り付ける",
    "howto.steps.3": "「○○」を自分のテーマに置き換えて送信",
    "howto.copy": "コピー",
    "howto.copied": "OK!",
    "howto.prompt.basic.label": "基本プロンプト",
    "howto.prompt.basic.code":
      "https://github.com/uminomae/project-design-theory\n\nこのrepoを読んでください。\nこのプロジェクトの知見やフレームワークを活用して\n「○○」を手伝ってください。",
    "howto.research.heading": "A. 調査・分析に使う",
    "howto.research.desc":
      "このプロジェクトの理論構造や調査手法を、自分のテーマに転用できます。",
    "howto.research.ex1":
      "「Doing・Being・Falling の三つの基底で、自分のプロジェクトを見直したい」",
    "howto.research.ex2":
      "「30領域の三角測量手法を参考に、○○を多角的に調査して」",
    "howto.research.ex3":
      "「創造の5段階モデルで、私の創作プロセスを構造化したい」",
    "howto.research.ex4":
      "「生存と信頼の信号の見方で、チームの関係性を分析したい」",
    "howto.prompt.research.label": "調査向けプロンプト",
    "howto.prompt.research.code":
      "https://github.com/uminomae/project-design-theory\n\nこのrepoを読んで、中にある理論構造\n（Doing/Being/Falling の三つの基底、創造の5段階モデル、\n生存と信頼の信号、三角測量など）を参考に、\n「○○」というテーマを多角的に分析してください。",
    "howto.harness.heading": "B. LLM協働環境を自分のプロジェクトに導入する",
    "howto.harness.desc":
      "CLAUDE.md と docs/rules/（判断の仕方・誤りの型・書き方・調べ方）の設計を参考にできます。",
    "howto.harness.ex1":
      "「CLAUDE.mdと規約の設計を参考に、LLM協働環境を構築したい」",
    "howto.harness.ex2":
      "「LLMが繰り返す誤りを型にまとめ、書く前に確かめる仕組みを作りたい」",
    "howto.prompt.harness.label": "ハーネス導入プロンプト",
    "howto.prompt.harness.code":
      "https://github.com/uminomae/project-design-theory\n\nこのrepoの CLAUDE.md と docs/rules/ を読んで、\nLLMと協働して調べ・書くための規約\n（判断の仕方・誤りの型・書き方・調べ方）の設計を分析して、\n私のプロジェクトにも導入する方法を提案してください。",
    "howto.thinking.heading": "C. 思考の整理・対人スキル",
    "howto.thinking.ex1":
      "「感情処理やメタ認知のフレームワークを私の状況に当てはめて」",
    "howto.thinking.ex2": "「違和感をすぐに解かず、問いのまま持つ（抱持）やり方を考えたい」",
    "howto.thinking.ex3":
      "「5段階モデル（場→波→縁→渦→束）で創作プロセスを設計して」",
    "howto.era.heading": "D. AI の時代に、このサイトをどう使うか",
    "howto.era.desc":
      "AI によって、確かめられないまま通ってきた正解めいたものが照らされていきます。そのとき差になるのは、受け止める側の量かもしれません。読み物「<a href=\"./reader/capacity-after-ai.html\">AI の時代に、差になるスキルは何か</a>」に、その見立てと、このサイトが手伝えることを置いています。",
    "howto.map.heading": "なぜ1つのURLで済むのか",
    "howto.map.desc":
      "四つの論を一つのrepoにまとめています（pd/・cs/・as/・ks/）。LLMがそれらを辿り、目的に合う知見を引き出します。",
    "howto.map.colTitle": "ページタイトル",
    "howto.map.colContent": "コンテンツ概要",
    "howto.map.pd":
      "Doing（やること）・Being（起きていること）・Falling（引かれて起きてしまうこと）を包含するプロジェクトの構想・設計・実行の理論",
    "howto.map.cs.title": "創造とは",
    "howto.map.cs":
      "物事が生まれるとき、どんな構造と過程をたどるのか。30 の分野の論を並べ、五つの段（場 → 波 → 縁 → 渦 → 束）で書く探究",
    "howto.map.as.title": "意識とは",
    "howto.map.as":
      "人は、何で世界を切り取っているのか。生き延びられるか（生存）と、つながっていられるか（信頼）の二つの信号から見る探究",
    "howto.map.ks.title": "欠損駆動思考とは",
    "howto.map.ks":
      "記号の上では 0 と出るところで、人は何を感じているのか。欠けている感じや違和感を駆動源にする、思考や精神の構えを見る探究",
    "howto.tips.1": "具体的に「何をしたいか」を伝えるほど良い結果が出ます",
    "howto.tips.2": "「cs/・as/・ks/ も見て」と追加すると、深掘りされます",
    "howto.tips.3": "Claude.ai、ChatGPT、Gemini など、どのLLMでも使えます",
    "howto.note":
      "MIT License — 商用利用・改変・再配布すべて自由です。コピーや改変したものを配るときは、著作権表示と許諾の文（LICENSE）を残してください。詳細は repo の LICENSE ファイルをご覧ください。",
    "slides.trigger": "プレゼン資料",
    "slides.title": "プレゼン資料",
  },
  en: {
    "menu.toggle": "Menu",
    "menu.sites": "Sites",
    "menu.home": "HOME",
    "menu.projectDesignHome": "PROJECT DESIGN HOME",
    "menu.wiki": "WIKI",
    "menu.kesson": "KESSON-DRIVEN",
    "menu.creation": "CREATION",
    "menu.awareness": "CONSCIOUSNESS",
    "menu.researchNotes": "Research Notes",
    "menu.readings": "Readings",
    "menu.loveDrivenDev": "What I Want to Call Love-Driven Development (beta)",
    "menu.handover": "HANDOVER TO LLMS (JA)",
    "menu.about": "ABOUT THIS SITE (JA)",
    "menu.tools": "Tools",
    "menu.toolScreener": "Breadth-of-View Screener",
    "controls.topBarAria": "Site controls",
    "controls.languageAria": "Language switcher",
    "hero.notice":
      'Many times, I have experienced <a href="./reader/love-driven-dev.html">what I want to call Love-Driven Development</a>.<br>Here, a project is an event that includes not only "Doing" but also "Being."',
    "search.label": "Ask Claude about this site",
    "search.button": "Ask",
    "search.note": "Find a page, ask what a term means, or ask where to start. A claude.ai chat opens and Claude answers by reading this site (a claude.ai account is needed).",
    "search.how.summary": "What happens when you press it",
    "search.how.body":
      "<p>What is fixed by how the systems work, without having to trust the author of this site:</p><ul><li>This site is a set of static pages on GitHub Pages and cannot run a program on a server. There is nowhere for your question or the answer to be received.</li><li>claude.ai opens in a new tab with its link to this page cut. By the rules of the browser, this page cannot read what is in the claude.ai tab (Claude's answer or your account).</li><li>claude.ai currently only puts the question into the input box; you are the one who sends it. You can read the whole text and edit or delete it before sending.</li></ul><p>What is not guaranteed by the systems:</p><ul><li>The wording of the question and the pages Claude reads are written by the author of this site. A malicious author could slip instructions to Claude into them. Read the question before sending, and do not take the answer on trust.</li><li>You can check what the scripts on this page do in <a href=\"https://github.com/uminomae/project-design-theory\">the public source</a>. The HOME page uses Google Analytics to count visits (the scripts of this site do not send the text of your question).</li></ul>",
    "hero.aboutAria": "About this site",
    "toc.title": "Contents",
    "pageTop.aria": "Back to the top of the page",
    "toc.button": "☰ Contents",
    "toc.open": "Open contents",
    "toc.close": "Close",
    "section.overview.label": "Overview",
    "section.overview.title": "What is project design",
    "overview.p1":
      "The work of envisioning, designing and, while proceeding, remaking both the shape of a project and its way of proceeding itself. Design here means not visible form but the work of envisioning and caring for what lies ahead.",
    "overview.flow.label": "The flow of thought",
    "overview.flow.s1": "Envision",
    "overview.flow.s2": "Design",
    "overview.flow.s3": "Remake while proceeding",
    "overview.flow2.label": "The flow of experience (perhaps)",
    "overview.flow2.s1": "Falling",
    "overview.flow2.s2": "Being",
    "overview.flow2.s3": "Doing",
    "overview.flow.cap": "The two lay out the same work from different directions. While we proceed by the flow of thought, the flow of experience is moving at the same time.",
    "overview.more": "“<a href=\"./reader/susumekata.html\">Introduction to Project Design</a>” (in Japanese) gives working definitions of the terms needed to explain this definition (project, project management, plan, design), and then looks closely at the view of designing the way of proceeding itself.",
    "overview.p2":
      "We set the frame with the definition, scope, and domain, and organize what lies within it on three bases: Doing (what we do), Being (what is happening), and Falling (what happens as we are drawn in).",
    "overview.definition.title": "Definition",
    "overview.definition.item1":
      "Envisioning, designing, and executing projects",
    "overview.definition.item2":
      "Envisioning and designing execution and management methods",
    "overview.scope.title": "Scope",
    "overview.scope.body":
      "Primarily applicable to profit and non-profit enterprises (the scope of demonstration). To any purposeful endeavor — such as research or life itself — it extends by structural analogy (an attempt, not a proof).",
    "overview.domain.title": "Domain",
    "overview.domain.body":
      "Communication (information processing + emotional processing) and environmental adaptation (management studies, etc.)",
    "section.doing.label": "Doing",
    "section.doing.title": "Doing",
    "section.doing.body": "To me, doing looks like this. Management studies have built up much knowledge on how to proceed once the problem to solve is in view. What I can add may lie before that. When the outlook for whether I can survive and whether I can stay connected (trust) drifts from what I actually experience, a sense of lack or unease arises. If I hold it as a question instead of resolving it at once (Kesson-Driven Thinking), envisioning and planning begin from there. I think the way of proceeding itself can also be re-envisioned in this way, while proceeding.",
    "doing.principles.title": "Principles of Action",
    "doing.principles.item1": "Embrace diverse values",
    "doing.principles.item2": "Achieve balance",
    "doing.principles.item3": "Continuously adapt to the situation",
    "doing.environment.title": "Environmental Adaptation",
    "doing.environment.body":
      "Organization of material conditions based on PMBOK 7th Edition, etc. This site treats these as prerequisite knowledge and focuses on non-material conditions.",
    "doing.communication.title": "Communication",
    "doing.communication.body":
      "Information processing and emotional processing. We focus on the emotional aspects perceived through our inner responses.",
    "pill.kesson": "Kesson-Driven Thinking",
    "section.being.label": "Being",
    "section.being.title": "Being",
    "section.being.body":
      "To me, what happens in a project looks like this. In a field, a stable state like the sea before waves rise, differences arise as waves, unlike things meet and collide at the edge, a whole stands up as a vortex, and a new form remains as a bundle. I think it may look this way because I cut the world with two signals: whether I can survive, and whether I can stay connected (trust). Consciousness, too, may be one of the vortices cut out in this way.",
    "pill.creationModel": "Model of Creation",
    "pill.awarenessModel": "What Is Consciousness",
    "section.direction.label": "Drivers",
    "section.direction.title": "What Drives Projects",
    "section.falling.label": "Falling (Becoming)",
    "section.falling.title": "Falling",
    "section.falling.body":
      "Neither what we intend to do (Doing) nor what is simply happening (Being): being drawn by something I want to call Love, so that it happens, with me as the place where it happens. As in falling in love, I feel I am not outside what is happening but inside it. And what I end up becoming and what I try to become seem to stay distinguishable while moving as one. Both may be faces of what is called the middle voice. I think what drives projects may lie here.",
    "repo.loveDrivenDev": "What I Want to Call Love-Driven Development (beta)",
    "repo.loveDrivenDevDesc":
      "What am I driven by when I carry out a project? A reader that looks for what moves people and projects (the driving source)",
    "section.questions.label": "Exploration log",
    "section.questions.title": "Exploration Log",
    "section.questions.body":
      "Questions that came up along the way in Project Design, with their current answers. Each one is a reader that is being researched and updated. The newest come first. The pages are in Japanese.",
    "shelf.self": "Looking at the self",
    "shelf.number": "Numbers and rotation",
    "shelf.org": "Management and organizations",
    "log.tagQ": "Question",
    "log.tagA": "Current answer",
    "log.modalTitle": "Exploration Log",
    "log.more": "Open the rest of the log (5)",
    "log.eulerUnfolded.q": "Doesn't the Zen circle look like the unit circle?",
    "log.eulerUnfolded.a": "The identity is an equation about a circle, yet e appears in it. Take the quaternions as the base, with the plane and the number line as the levels below, and e starts to look like the interpreter between the circle's world and straight coordinates, with Euler's identity as the one point where two circles meet.",
    "log.eulerUnfolded.t": "What Euler's identity folds away",
    "log.ftaAnalogy.q": "When a question searched only on the knowable side shows \"no answer\", is there really none?",
    "log.ftaAnalogy.a": "Perhaps it is not that there is no answer, but that one axis to search along is missing. The self, too, may be several selves standing on equal terms, of which we can perceive only one right now.",
    "log.ftaAnalogy.t": "Structural analogies from the fundamental theorem of algebra",
    "log.noRoadAhead.q": "Do we move toward the future, or does the future come to us?",
    "log.noRoadAhead.a": "I see two frames for seeing time, and I think both are right. Talking and deciding without knowing which one we are using may be what breeds misunderstanding.",
    "log.noRoadAhead.t": "The direction of time",
    "log.juliaPotential.q": "Is what drives an entrepreneur a potential like a Julia set, felt as God, love or beauty?",
    "log.juliaPotential.a": "Within each step of an entrepreneur, something like the self multiplying with the self seems to happen. If the self is not one, the selves being multiplied may themselves be possibilities not yet given form.",
    "log.juliaPotential.t": "The entrepreneur's recurrence and the Julia set",
    "log.peirceLove.q": "How close is Peirce's creative love to what I want to call Love?",
    "log.peirceLove.a": "In 1893 Peirce put forward, while granting it could not be proved, that growth comes only from love. There he wrote that we are drawn to an idea even before we hold it.",
    "log.peirceLove.t": "Peirce's creative love and abduction",
    "log.gravityLove.q": "A center that does not move, holds nothing, cannot see itself, yet turns everything around it. Is love like that?",
    "log.gravityLove.a": "I see a leader's role as deciding, but the role of their being is still unknown. Being itself may be the source, and even the leader may be drawn toward a love-like center.",
    "log.gravityLove.t": "Is love like gravity?",
    "log.threeSeven.q": "Where does the felt sense come from that a team is best at 3 and tops out at 7?",
    "log.threeSeven.a": "No best size can be named, but each size works differently. Reading multiplication as rotation, and under one stated assumption, the sizes that stay closed narrow to 3 and 7; this is still being checked.",
    "log.threeSeven.t": "Why only 3 and 7 are special",
    "log.waveVortex.q": "Is the universe made of \"things\" or of \"flows\"?",
    "log.waveVortex.a": "It checks how far physics and the history of ideas support the intuition that the universe is made of phenomena like vortices in the sea, keeping evidence, interpretation and conjecture apart.",
    "log.waveVortex.t": "Vortices between waves (What Is Creation)",
    "shelf.mind": "Workings of the mind",
    "doing.sub.environment": "Management",
    "doing.sub.abilities": "What Are Abilities",
    "doing.sub.emotional": "Emotional processing",
    "being.sub.mathPhysics": "Environment",
    "shelf.thinking": "What Is Thinking",
    "shelf.love": "Love and driving sources",
    "shelf.translations": "Source texts in Japanese translation",
    "shelfItem.managementDrivers": "How far do management ideas work?",
    "shelfItem.mintzbergSchools": "Mintzberg's schools, seen through driving sources and the flow of creation",
    "shelfItem.nonakaComplement": "Aiming for Ikujiro Nonaka's ideal: what to watch out for",
    "shelfItem.businessDesignSyllabus": "Could Love-Driven Development be taught as a course in project design?",
    "shelfItem.cognitiveAbilities": "What has been counted as intellectual ability",
    "shelfItem.thinking": "What Is Thinking",
    "shelfItem.reasoning": "What Is Reasoning",
    "shelfItem.analogy": "Analogy, and the ability to see structural similarity",
    "shelfItem.intelligenceStructure": "How intelligence has been divided up",
    "shelfItem.executiveFunctions": "Executive functions and working memory",
    "shelfItem.unsupportedAbilityModels": "Well-known ways of dividing abilities that did not survive measurement",
    "shelfItem.creativeThinking": "What Is Creative Thinking",
    "shelfItem.decisionMaking": "What Is Decision-Making",
    "shelfItem.softSkills": "What Are Soft Skills and Non-Cognitive Skills",
    "shelfItem.interpersonalAbilities": "Abilities for relating to people",
    "shelfItem.thinkingDispositions": "The dispositions and stamina that set thinking in motion",
    "shelfItem.inseparableAbilities": "Where thought, psyche, and bodily knowing cannot be separated",
    "shelfItem.emergingAbilities": "Abilities newly drawing attention",
    "shelfItem.metacognition": "What Is Metacognition",
    "shelfItem.capacityAfterAi": "In the age of AI, which skills make the difference?",
    "shelfItem.developmentalStages": "What Are the Stages of Psychological Development",
    "shelfItem.stagesDefense": "Developmental stages and psychological defense mechanisms",
    "shelfItem.intrinsicMotivation": "What Is Intrinsic Motivation",
    "shelfItem.defenseMechanisms": "What Are Psychological Defense Mechanisms",
    "shelfItem.anxiety": "What Is Anxiety",
    "shelfItem.personality": "What Is Personality",
    "shelfItem.forgivenessSalvation": "What Are Forgiveness and Salvation",
    "shelfItem.anshin": "What Is Anshin (Peace of Mind)",
    "shelfItem.negativeCapability": "What Is Negative Capability",
    "shelfItem.selfRealization": "What Is Self-Realization",
    "shelfItem.psychologicalWellBeing": "What Is Psychological Well-Being",
    "shelfItem.kousou": "What Is Kōsō (Vision and Conception)",
    "shelfItem.design": "What Is Design (Beyond Visual Form)",
    "doing.sub.aiSociety": "What Is an AI Society",
    "shelfItem.productionApparatus": "How the Production Apparatus Changes",
    "shelfItem.comprehensionDebtTerm": "What Is Comprehension Debt?",
    "shelfItem.comprehensionDebt": "Was Something Like Comprehension Debt Always with Us?",
    "shelfItem.empathy": "What Is Empathy",
    "shelfItem.shikan": "What Is Shikan (Calming and Insight)",
    "shelfItem.toJames": "The road to James",
    "shelfItem.breathFilter": "The sound of breathing that went unheard",
    "shelfItem.nondual": "What Is Funi (Nonduality)",
    "shelfItem.viaVulnerability": "Knowing the whole from its vulnerabilities",
    "shelfItem.complexPlane": "Thinking on the complex plane",
    "shelfItem.rotationMultiplication": "Multiplication that rotates",
    "shelfItem.angleRotation": "From trigonometry to the complex plane: it was a story of angles for handling rotation",
    "shelfItem.eulerFormula": "Euler's formula",
    "shelfItem.fundamentalTheoremOfAlgebra": "The fundamental theorem of algebra",
    "shelfItem.subtractionKinds": "Many kinds of subtraction",
    "shelfItem.gravityWell": "What Is a Gravity Well",
    "shelfItem.einsteinRosenBridge": "A Bridge That Connects but Cannot Be Crossed",
    "shelfItem.lookingCloser": "What Happens When You Look Ever Closer",
    "shelfItem.loveHistory": "What has been said about Love",
    "shelfItem.lifeDrivers": "What has been seen as the driver of a life?",
    "shelfItem.goodSelfDestruction": "The self-destruction of the good",
    "shelfItem.beauty": "What Is Beauty",
    "shelfItem.peirceEvolutionaryLove": "Peirce, “Evolutionary Love” (1893)",
    "shelfItem.peirceLawOfMind": "Peirce, “The Law of Mind” (1892)",
    "shelfItem.peirceGlassyEssence": "Peirce, “Man's Glassy Essence” (1892)",
    "shelfItem.williamJamesSelf": "William James's “I and Me”, read in the original texts",
    "shelfItem.tMandeville": "Mandeville, “The Grumbling Hive” (The Fable of the Bees, 1714)",
    "shelfItem.tHamilton": "Hamilton, “On the Philosophy of the Unconditioned” (1829)",
    "shelfItem.tQuetelet": "Quetelet, Letters on the Theory of Probabilities (1846)",
    "shelfItem.tHelmholtz": "Helmholtz, On the Conservation of Force (1847)",
    "shelfItem.tHerapath": "Herapath, Mathematical Physics (1847)",
    "shelfItem.tClausius1850": "Clausius, “On the Moving Force of Heat” (1850)",
    "shelfItem.tRankine": "Rankine, “On the Mechanical Action of Heat” (1850)",
    "shelfItem.tHerschel": "Herschel, “Quetelet on Probabilities” (1850)",
    "shelfItem.tKronig": "Krönig, “Outline of a Theory of Gases” (1856)",
    "shelfItem.tClausius1857": "Clausius, “On the Kind of Motion We Call Heat” (1857)",
    "shelfItem.tBuckle": "Buckle, History of Civilization in England (1857)",
    "shelfItem.tDarwinWallace": "Darwin and Wallace, the Linnean Society papers (1858)",
    "shelfItem.tMansel": "Mansel, The Limits of Religious Thought (1858)",
    "shelfItem.tMaxwell": "Maxwell, “Illustrations of the Dynamical Theory of Gases” (1860)",
    "shelfItem.tDarwinSketch": "Darwin, “An Historical Sketch” (Origin of Species, 3rd ed., 1861)",
    "shelfItem.tDraper": "Draper, History of the Intellectual Development of Europe (1863)",
    "shelfItem.tJamesSr": "Henry James Sr., Substance and Shadow (1863)",
    "shelfItem.tKolliker": "Kölliker, “On the Darwinian Theory of Creation” (1864)",
    "shelfItem.tMill": "Mill, An Examination of Sir William Hamilton's Philosophy (1865)",
    "shelfItem.tThomson": "Thomson, “Heat” (Encyclopaedia Britannica, 9th ed., 1880)",
    "shelfItem.tNaegeli": "Nägeli, A Mechanico-Physiological Theory of Descent (1884)",
    "shelfItem.tNewcomb": "Newcomb, Principles of Political Economy (1886)",
    "shelfItem.tWeismann": "Weismann, “The Significance of Sexual Reproduction in the Theory of Natural Selection” (1886)",
    "shelfItem.tCarus": "Carus, “Mr. Charles S. Peirce's Onslaught on the Doctrine of Necessity” (1892)",
    "shelfItem.psychologicalSafety": "<a href=\"./reader/psychological-safety-en.html\" hreflang=\"en\">What Is Psychological Safety</a>",
    "shelfItem.conjugateVector": "The ability to apply a conjugate vector (🚧 under construction)",
    "shelfItem.lookingAtAbilities": "Looking at abilities",
    "section.tools.label": "Tools",
    "section.tools.title": "Tools",
    "section.tools.body":
      "Pages to try for yourself, as prompts to notice how you see.",
    "section.aboutSite.label": 'About this site',
    "section.aboutSite.title": 'About This Site',
    "section.aboutSite.toc": "<p>The final aim of this site is to build a theory of project design. HOME is the table of contents of something like a textbook of that theory. pjdhiro's own way of working (Love-Driven Development) is one of the cases the theory draws on, and the three inquiries, What Is Creation, What Is Consciousness and Kesson-Driven Thinking, are parts the theory draws on (<a href=\"./reader/about.html#このサイトは何か\">What this site is</a>).</p><p>The theory is still being made, but the site can already be used in two ways. One is as a reference, reading from the overviews into the standalone pages and from the citations into the original sources. The other is to load into your own AI the settings that write down pjdhiro's way of seeing and judging, along with the dictionary those settings draw on. Steps and example prompts are in <a href=\"./reader/about.html#論ができあがる途中での使い方\">How to use it while the theory is still being made</a> and <a href=\"./reader/about.html#ai-に読ませて使う\">Using it with an AI</a>.</p><p>Most of the text was written by Claude (an AI by Anthropic), which researched the questions pjdhiro asked. pjdhiro has not checked everything. What can be read as pjdhiro's judgment is only what is quoted as pjdhiro's words and the views and decisions written in the rules (<a href=\"./reader/about.html#どう作っているか\">How it is made</a>).</p><p>In many places the text keeps the usual view as one face and adds another face to it. A list of those places opens from <a href=\"./reader/about.html#読む前に\">Before reading</a>. An assessment of this site against public standards is under construction in <a href=\"./reader/about.html#このサイトを外の物差しで測る\">Measuring this site with outside yardsticks</a>. Entry points such as the slides, the Wiki and GitHub are in <a href=\"./reader/about.html#全体を見渡す\">Seeing the whole</a>.</p>",
    "section.aboutSite.link": 'About this site (in Japanese)',
    "section.references.label": "Influences",
    "section.references.title": "Influences",
    "section.references.body":
      "Pages that gather, by field, the theories that have influenced pjdhiro, and source texts read in Japanese translation.",
    "repo.refPsychology": "Psychology",
    "repo.refPsychologyDesc":
      "Psychoanalysis and developmental psychology: the scholar, a short note on the main theory, and pjdhiro's impression (Japanese)",
    "repo.refManagement": "Management",
    "repo.refManagementDesc":
      "Strategy, finance, marketing, project management, innovation, and organizations: the edition pjdhiro read, and pjdhiro's impression (Japanese)",
    "repo.screener": "Breadth-of-View Screener",
    "repo.screenerDesc":
      "Perspective, metacognition, and inclusiveness — 16 questions with 5 options each to see how much you take in. The 6.0 and 6.5 bands also look at whether things are seen as distinct yet not separate. (Japanese only)",
    "knowledge.designThinking.title": "What is Design Thinking?",
    "knowledge.trust.title": "What is Trust?",
    "knowledge.value.title": "What is Value?",
    "modal.aboutTitle": "About this site",
    "modal.close": "Close",
    "modal.knowledgeTitle": "Research note",
    "knowledge.pdf.pending": "PDF pending",
    "knowledge.pdf.open": "Open PDF",
    "howto.triggerLabel": "Let AI Read",
    "howto.title": "Let AI Read This Project",
    "howto.steps.heading": "Start in 3 Steps",
    "howto.steps.1": "Open an LLM (Claude.ai / ChatGPT / Gemini, etc.)",
    "howto.steps.2": "Copy and paste the prompt below",
    "howto.steps.3": 'Replace "○○" with your topic and send',
    "howto.copy": "Copy",
    "howto.copied": "OK!",
    "howto.prompt.basic.label": "Basic Prompt",
    "howto.prompt.basic.code":
      "https://github.com/uminomae/project-design-theory\n\nPlease read this repo.\nUsing the knowledge and frameworks in this project,\nhelp me with \"○○\".",
    "howto.research.heading": "A. Use for Research & Analysis",
    "howto.research.desc":
      "Apply the theoretical structures and research methods in this project to your own topic.",
    "howto.research.ex1":
      '"I want to review my project through the three foundations of Doing, Being, and Falling"',
    "howto.research.ex2":
      '"Research ○○ from multiple angles using the 30-domain triangulation method"',
    "howto.research.ex3":
      '"I want to structure my creative process using the Five-Stage Model of Creation"',
    "howto.research.ex4":
      '"I want to analyze team dynamics through the signals of survival and trust"',
    "howto.prompt.research.label": "Research Prompt",
    "howto.prompt.research.code":
      "https://github.com/uminomae/project-design-theory\n\nPlease read this repo, and using the\ntheoretical structures within (the three foundations of Doing/Being/Falling,\nFive-Stage Model of Creation, the signals of\nsurvival and trust, triangulation, etc.), analyze the topic\n\"○○\" from multiple perspectives.",
    "howto.harness.heading": "B. Set Up LLM Collaboration in Your Project",
    "howto.harness.desc":
      "Reference the design of CLAUDE.md and docs/rules/ (how to judge, recurring error types, how to write, how to research).",
    "howto.harness.ex1":
      "\"I want to build an LLM collaboration environment based on the CLAUDE.md and rules design\"",
    "howto.harness.ex2":
      "\"I want to sort an LLM's recurring errors into types and check them before writing\"",
    "howto.prompt.harness.label": "Harness Setup Prompt",
    "howto.prompt.harness.code":
      "https://github.com/uminomae/project-design-theory\n\nPlease read CLAUDE.md and docs/rules/ in this repo,\nanalyze the design of the rules for researching and\nwriting with an LLM (how to judge, recurring error types,\nhow to write, how to research), and suggest how to\nintroduce it to my project.",
    "howto.thinking.heading": "C. Organize Thinking & Interpersonal Skills",
    "howto.thinking.ex1":
      '"Apply the emotional processing and metacognition framework to my situation"',
    "howto.thinking.ex2":
      '"I want to think about how to keep unease as a question (holding) instead of resolving it at once"',
    "howto.thinking.ex3":
      '"Design a creative process using the 5-stage model (Field → Wave → Edge → Vortex → Bundle)"',
    "howto.era.heading": "D. How to Use This Site in the AI Era",
    "howto.era.desc":
      "With AI, “correct-looking” answers that were never checked are coming to light. What sets people apart then may be the capacity to receive rather than to produce. The reader “<a href=\"./reader/capacity-after-ai.html\">AI の時代に、差になるスキルは何か</a>” (in Japanese) sets out this view and what this site can help with.",
    "howto.map.heading": "Why One URL Is Enough",
    "howto.map.desc":
      "The four theories live in one repo (pd/, cs/, as/, ks/). The LLM follows them to find knowledge that fits your purpose.",
    "howto.map.colTitle": "Page Title",
    "howto.map.colContent": "Content Overview",
    "howto.map.pd":
      "Theory of project envisioning, design, and execution encompassing Doing, Being, and Falling",
    "howto.map.cs.title": "What Is Creation",
    "howto.map.cs":
      "What structure and process does something follow when it comes into being? An exploration that sets theories from 30 fields side by side and writes them in five stages (Field → Wave → Edge → Vortex → Bundle)",
    "howto.map.as.title": "What Is Consciousness",
    "howto.map.as":
      "What do people cut the world with? An exploration through two signals: whether we can survive, and whether we can stay connected (trust)",
    "howto.map.ks.title": "What Is Kesson-Driven Thinking",
    "howto.map.ks":
      "What do people sense where symbols read zero? An exploration of a stance of mind driven by a sense of lack or unease",
    "howto.tips.1":
      "The more specific you are about your goal, the better the results",
    "howto.tips.2":
      "Adding \"also check cs/, as/, ks/\" enables deeper exploration",
    "howto.tips.3": "Works with any LLM: Claude.ai, ChatGPT, Gemini, etc.",
    "howto.note":
      "MIT License — Free for commercial use, modification, and redistribution. When you share copies or modified versions, keep the copyright and permission notice (LICENSE). See the LICENSE file in the repo for details.",
    "slides.trigger": "Slides",
    "slides.title": "Presentation Slides",
  },
};
