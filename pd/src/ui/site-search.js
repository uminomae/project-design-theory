// HOME の「このサイトについて、Claude に質問する」。ページを探す・言葉の意味を聞く・読む順を相談するなど、全般の問いを受ける。
// claude.ai のチャットを、問いとこのサイトの URL を入れて開く（https://claude.ai/new?q=）。
// サイトに鍵も費用も要らない。読む人に claude.ai のアカウントが要る。
// script が動かないときは、form がそのまま問いだけを ?q= で渡す。
const SITE_URL = 'https://uminomae.github.io/project-design-theory/';
const LLMS_URL = SITE_URL + 'llms.txt';
const BLOG_URL = SITE_URL + 'blog/';
// 問いは改行と続く空白を一つの空白にし、400 字で切る（長い指示を紛れ込ませにくくする）
const QUESTION_MAX = 400;

function buildPrompt(question, lang) {
    if (lang === 'en') {
        const head = `Please read the site "Project Design" (${SITE_URL}) and answer. The list of pages is in ${LLMS_URL}, and the blog is at ${BLOG_URL}. Add the URLs of the pages your answer is based on.`;
        return question
            ? `${head}\n\nQuestion: ${question}`
            : `${head}\n\nQuestion: What is this site about, and where should I start reading?`;
    }
    const head = `サイト「Project Design」（${SITE_URL}）を読んで答えてください。ページの一覧は ${LLMS_URL} に、ブログは ${BLOG_URL} にあります。答えの元にしたページの URL も添えてください。`;
    return question
        ? `${head}\n\n問い：${question}`
        : `${head}\n\n問い：このサイトは何について書いていて、どこから読むとよいですか。`;
}

export function bindSiteSearch(root = document) {
    const form = root.querySelector('[data-site-search]');
    if (!form) return;
    const input = form.querySelector('input[name="q"]');
    form.addEventListener('submit', (event) => {
        event.preventDefault();
        const lang = document.documentElement.lang === 'en' ? 'en' : 'ja';
        const question = (input?.value || '').replace(/\s+/g, ' ').trim().slice(0, QUESTION_MAX);
        const prompt = buildPrompt(question, lang);
        window.open('https://claude.ai/new?q=' + encodeURIComponent(prompt), '_blank', 'noopener');
    });
}
