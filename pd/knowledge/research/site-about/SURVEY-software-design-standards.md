# ソフトウェア設計の標準が、部品をどう分けているか（調べの記録）

2026-12-16。HTML の種類と種類ごとの決まりを決めるときに、種類の名前と決まりを付ける語彙として引くための記録。合うかどうかの審査はしていない（標準をそのまま当て、収まらない所を拾う向き）。本体が有料の規格は、公式の用語集 SEVOCAB（https://pascal.computer.org/ 、SC 7 の決定で定義を無料で公開）にある定義だけを読んだ。

## 読めた範囲

| 標準 | 位置 | 読めた範囲 |
|---|---|---|
| SWEBOK Guide v4.0a（IEEE CS） | 知識体系（PMBOK に当たる位置） | 本文の全文 https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf |
| ISO/IEC/IEEE 42010:2022 | 公的規格 | 用語の定義（SEVOCAB）。概念モデルの解説 http://www.iso-architecture.org/42010/cm/ は運営者を確かめていない二次資料 |
| IEEE 1016-2009 | 公的規格（2020 から Inactive-Reserved） | 概要だけ https://standards.ieee.org/ieee/1016/4502/ |
| UML 2.5.1（OMG） | 仕様 | 正本の機械可読版（UML.xmi・StandardProfile.xmi）。PDF は開けていない https://www.omg.org/spec/UML/2.5.1/About-UML |
| C4 model | 事実上の標準 | https://c4model.com/abstractions |
| arc42 | 事実上の標準（テンプレート） | https://docs.arc42.org/section-5/ ・ https://arc42.org/overview |
| ISO/IEC 25010:2023・12207:2026・15289:2019・24765 | 公的規格 | 用語の定義（SEVOCAB） |

## 分け方

- SWEBOK：設計を architectural・high-level・detailed の三段に分ける。部品は components・modules・units・interfaces。記述は構造の記述（クラス図・コンポーネント図ほか）と振る舞いの記述（アクティビティ図・擬似コードほか）。API は「a set of signatures that are exported and available to the users of a library or a framework」（p.4-10）。
- 42010:2022：部品でなく、記述の型を定める（architecture description・view・viewpoint・concern・model kind・view component）。
- UML 2.5.1：Class・Component・Interface・Port・Package・Artifact・Node・Operation・DataType ほか。Artifact に付く stereotype に «Document»・«Executable»・«File»・«Library»・«Script»・«Source»。
- C4：person・software system・container・component・code の入れ子。component は「a grouping of related functionality encapsulated behind a well-defined interface」。
- arc42：building block を black box と white box の階層で下りる。black box の項目は Purpose/Responsibility・Interface(s)・Quality・file location・Fulfilled requirements・Open issues。文書全体は 12 節（Glossary を含む）。
- 12207：software item・software unit・system element・interface・information item。
- 15289：information item の型として description・plan・policy・procedure・record・report・request・specification。
- 24765：class・function・data・module の定義。

## 重なりとずれ

- component と interface は全部の標準にある。component は、取り替えられることと interface を実現することで定義される（SWEBOK・UML）。
- module は UML のメタクラスに無い。24765 ではコンパイルの単位、SWEBOK では設計の分割の単位。
- 15289 の情報の型（plan・procedure・specification など）は、部品の型とは別の軸。
- 42010・1016・SWEBOK の viewpoint は、部品の型でなく記述の型の層。

## 読めていないもの

ISO/IEC/IEEE 42010・25010・12207・15289・24765 の本体、IEEE 1016 の本文（有料）。UML 2.5.1 の仕様の PDF（自動取得が止められた。stereotype の説明文はそこにある）。ArchiMate・SysML・ISO/IEC/IEEE 26514・26515 は開いていない。
