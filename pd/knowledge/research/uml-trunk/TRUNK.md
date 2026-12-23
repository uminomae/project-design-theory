# 論の幹：線と根拠の表

`trunk.json` から `pd/scripts/uml_trunk.py` が作る。手で直さない。

状態：決まりは設計書 DESIGN-page-kinds.md §8.10（2026-12-23）。2026-12-23 に UML の書き方だけで描き直した。描き直した図は、しっくりくる、と判定済み（pjdhiro・2026-12-23）。そのあと、創造の現状分析の置き場を「現状を分析する」に決め（pjdhiro・2026-12-23）、⑬ を足し、作業の四つを一連の流れとして上から並べた。この版の図も、しっくりくる、と判定済み（pjdhiro・2026-12-23）

見せる一点：欠けに動かされた自分が、作業を通って環境へ応え、環境の変化と、確かめて直すことが、自分へ戻る

![論の幹の活動図](trunk.svg)

| 番号 | 線・見方（UML の要素） | 固さ（ステレオタイプ） | 根拠（本文の章と言い回し） | Claude の読みの分 |
|---|---|---|---|---|
| ① | 変化・イベント → 入力<br>InformationFlow（運ぶもの：変化・イベント） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「変化・イベントは、自分にも、作業にも入ります」 |  |
| ② | 変化・イベント → 作業：要求<br>InformationFlow（運ぶもの：要求） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「作業へ入るものは要求です」 |  |
| ③ | 出力 → 作業：作業へ進む<br>InformationFlow（運ぶもの：自分の出力） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「自分の出力は、作業（現状を分析する・構想する・設計する・実行する）へ進み」<br>[lack#欠けから構想や計画が始まる](https://uminomae.github.io/project-design-theory/reader/lack.html#%E6%AC%A0%E3%81%91%E3%81%8B%E3%82%89%E6%A7%8B%E6%83%B3%E3%82%84%E8%A8%88%E7%94%BB%E3%81%8C%E5%A7%8B%E3%81%BE%E3%82%8B)「構想や設計、計画はここから始まり」 |  |
| ④ | 作業 → アウトプット：応答<br>InformationFlow（運ぶもの：応答） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「作業から環境へは応答として出ます」 |  |
| ⑤ | 実行する → 設計する：フィードバック・改善<br>InformationFlow（運ぶもの：フィードバック） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「実行から設計へ、フィードバック・改善の矢印が戻ります」 |  |
| ⑥ | 駆動源：欠け → 入力：動かす<br>InformationFlow（運ぶもの：欠け） | 本文 | [ldd-love#それがプロジェクトの駆動源である](https://uminomae.github.io/project-design-theory/reader/ldd-love.html#%E3%81%9D%E3%82%8C%E3%81%8C%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AE%E9%A7%86%E5%8B%95%E6%BA%90%E3%81%A7%E3%81%82%E3%82%8B)「人はその欠けに動かされます」 |  |
| ⑦ | 心の現状分析 ― 現状を分析する<br>Comment | 本文 | [psyche-asis#fig-psyche-asis-views](https://uminomae.github.io/project-design-theory/reader/psyche-asis.html#fig-psyche-asis-views)「作業の始めの「現状を分析する」のうち、人の心のいまの状態を見るところです」 |  |
| ⑧ | Love駆動開発（駆動源が Love のときの全体）<br>Activity | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「駆動源が Love の場合の全体が、Love駆動開発です」 |  |
| ⑨ | 処理 → 駆動源：欠け：ずれを欠けと感じる<br>InformationFlow（運ぶもの：ずれ） | 読み | [ldd-love#それがプロジェクトの駆動源である](https://uminomae.github.io/project-design-theory/reader/ldd-love.html#%E3%81%9D%E3%82%8C%E3%81%8C%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AE%E9%A7%86%E5%8B%95%E6%BA%90%E3%81%A7%E3%81%82%E3%82%8B)「ずれは欠けとして感じられ」 | ずれを感じる所を、自分の「処理」から駆動源への線にした |
| ⑩ | アウトプット → 変化・イベント<br>InformationFlow（運ぶもの：アウトプット） | 読み | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「それを受けて起きる変化がアウトカムです」 | 受けて起きる変化が、次に自分と作業へ入る変化になり、一つの輪になる |
| ⑪ | 作業 → 自分：自己刷新<br>InformationFlow（運ぶもの：確かめて直したこと） | 読み | [ldd-concept#ldd-debug](https://uminomae.github.io/project-design-theory/reader/ldd-concept.html#ldd-debug)「作ったものだけでなく、作る人自身にも向いています」 | 確かめて直す行程が作る人に向くことを、作業から自分へ戻る線にした |
| ⑫ | 創造の現状分析 ― 現状を分析する<br>Comment | 本文 | [creation-framework#overview](https://uminomae.github.io/project-design-theory/reader/creation-framework.html#overview)「作業のうち、「現状を分析する」で使います」 |  |
| ⑬ | 実行する → 現状を分析する：分析をやり直す<br>InformationFlow（運ぶもの：フィードバック） | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「現状の分析も、実行してフィードバックを受けるたびにやり直します」 |  |
|  | 現状を分析する → 構想する<br>ControlFlow | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「作業の四つは、現状の分析から、構想、設計、実行へと続く、一連の流れです」 |  |
|  | 構想する → 設計する<br>ControlFlow | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「作業の四つは、現状の分析から、構想、設計、実行へと続く、一連の流れです」 |  |
|  | 設計する → 実行する<br>ControlFlow | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「作業の四つは、現状の分析から、構想、設計、実行へと続く、一連の流れです」 |  |
|  | 入力 → 処理<br>ControlFlow | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「段から次の段へ、三本の矢印が進みます」 |  |
|  | 処理 → 出力<br>ControlFlow | 本文 | [design-flow#図の読み方](https://uminomae.github.io/project-design-theory/reader/design-flow.html#%E5%9B%B3%E3%81%AE%E8%AA%AD%E3%81%BF%E6%96%B9)「段から次の段へ、三本の矢印が進みます」 |  |
