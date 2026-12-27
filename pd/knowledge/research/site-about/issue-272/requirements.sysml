// 試し：DESIGN-INTENT（版 0.2・2026-11-29）の目的を、SysML v2 の要求の形で書き直したもの。
// 書き方は OMG SysML v2.1 Beta 2 Part 1 の §7.21（requirement def・subject・stakeholder・concern def・frame・satisfy）。
// 構文の検査はしていない。正本ではない。正本の置き場（判断のページ q4）は未決。
// doc の文は DESIGN-INTENT の文。concern の文は Claude の読みで、出所を // で添える。出所の無い concern は書かない。

package ProjectDesignTheorySystem {

    // ---- 主語の候補（B の論点：何のシステムか） ----
    // DESIGN-INTENT は repo 全体を一つに見て、途中の二つの姿を分ける。
    // 設計書 §1（2026-12-16）は、LLM エージェントに入れて使うソフトウェアと見る。
    part def Theory;            // プロジェクトデザイン論そのもの（G0 の主語）
    part def AiImportPackage;   // 途中の姿 1：設定・辞書・働き（G1〜G4 の主語）
    part def ReaderReference;   // 途中の姿 2：公開ページと高校生向けの解説（R1・R2 の主語）
    part def Repo {             // repo 全体。二つの姿を部分に持つと置いた（Claude の読み）
        part aiImport : AiImportPackage;
        part reference : ReaderReference;
    }

    // ---- ステークホルダー ----
    // 決め（2026-12-20・判断のページ q8）：使う側は分けない。読んで活用したい人の全員を一つに置き、AI エージェントも含める。
    // C4 の見方では読み手と読み手の LLM を描き分けるが、要求の見方では一つ（見方ごとに読み替える・設計書 §1.2）。
    part def User;                    // 読んで活用したい人。人と AI エージェントを含む
    part def pjdhiro;                 // 作る・判定する
    part def PjdhiroClaude;           // 書く手伝い。使う側には数えない

    // ---- 懸念 ----
    concern def UseConcern {
        // 読んで活用できるか。出所：DESIGN-INTENT §2.3「読者は、それで何の役に立つのかと問う」と、q8 の決め
        subject repo : Repo;
        stakeholder user : User;
    }
    concern def JudgeLikePjdhiroConcern {
        // 出所：DESIGN-INTENT G1「LLM が pjdhiro と同じように判断できる状態を目標にする」
        subject aiImport : AiImportPackage;
        stakeholder owner : pjdhiro;
    }
    concern def SummaryLossConcern {
        // 出所：DESIGN-INTENT §6.3「要約は、検出の要になる衝突（二面性・逆説）を落としやすい」
        subject repo : Repo;
        stakeholder user : User;
        stakeholder owner : pjdhiro;
    }

    // ---- 要求 ----
    // G0 は要求でなく、pjdhiro の目的（懸念）として置く（2026-12-20 決め・P1）。
    // 論ができたかは、要求の確かめ方では測らず、pjdhiro が判断する。G1〜R2 はこの目的に答える要求として並べる。
    concern def <'G0'> BuildTheory {
        doc /* プロジェクトデザイン論を作る。HOME は、その論の教科書のようなものの目次。
             * 目次の背骨は、Doing・Being・Falling の三つの基底 */
        subject theory : Theory;
        stakeholder owner : pjdhiro;
    }

    requirement def AiImportRequirements {
        subject aiImport : AiImportPackage;
        frame concern goal : BuildTheory;
        stakeholder user : User;
        requirement <'G1'> formalizeTacitKnowledge {
            doc /* 暗黙知を形式化する。LLM が pjdhiro と同じように判断できる状態を目標にする */
            frame concern judgeLike : JudgeLikePjdhiroConcern;
        }
        requirement <'G2'> detectBugs {
            doc /* 文章・論・施策に含まれる誤解（バグ）の発生源と症状を検出する。
                 * 一つの対象に複数のルールを、テストスイートのように多面的に当てる */
            frame concern use : UseConcern;
        }
        requirement <'G3'> supportTransition {
            doc /* 検出の結果を通じて、読者の発達段階の移行を支え、誤解そのものを減らす */
            frame concern use : UseConcern;
        }
        requirement <'G4'> organizeMan {
            doc /* 人類の man（説明書）のようなものを整理していく */
            frame concern use : UseConcern;
            // 論点 D4：設計書 §11（2026-12-17）は、人類の man は別の切り口で整理するとしている。
        }
    }

    requirement def ReferenceRequirements {
        subject reference : ReaderReference;
        frame concern goal : BuildTheory;
        stakeholder user : User;
        frame concern use : UseConcern;
        requirement <'R1'> readablePages {
            doc /* 公開ページを、AI 用の md から作る読み物として置く。論を知らない読者も、
                 * 概説から独立ページへ、出典から原典へ辿れるようにする
                 * （読書ガイドとしての働き。宣言はせず、形で示す） */
        }
        requirement <'R2'> highSchoolDigest {
            doc /* 高校生向けの解説を、公開ページから短くシンプルに書き直して置く */
        }
    }

    // ---- 満たす（satisfy）：A の表で埋める。今は形だけ ----
    // 例：satisfy ReferenceRequirements::readablePages by <ページの種類「目次」・「出典」の決まり>;
    // 目的とするもの・目的としないもの（N1〜N4）は、要求の否定（not satisfy）でなく、範囲の外として別に持つ。
}
