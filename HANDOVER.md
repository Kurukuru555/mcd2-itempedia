# マイクラダンジョンズ2 アイテム図鑑 — Antigravity 開発引継ぎドキュメント

最終更新: 2026-12-27

## 1. プロジェクト概要・公開先

- **アプリ名**: マイクラダンジョンズ2 アイテム図鑑（`mcd2-itempedia`）
- **公開URL（GitHub Pages）**: `https://kurukuru555.github.io/mcd2-itempedia/`
- **GitHubリポジトリ**: `https://github.com/Kurukuru555/mcd2-itempedia`（Public / `main` ブランチ root 配信）
- **マスターデータ（Google スプレッドシート）**:
  - タイトル: `マイクラダンジョンズ2 装備一覧（おすすめ統合版）`
  - URL: `https://docs.google.com/spreadsheets/d/1lHBRNw5l57kNe-4uAktC426BX80qAgVRlUnYAtLY8G4/edit`
  - タブ構成（7シート）: `概要・サマリー` / `武器` / `防具` / `アーティファクト` / `タリスマン` / `最強ビルド` / `エンチャント本`

## 2. 現行ファイル構成と技術スタック

- **リポジトリ内ファイル**: `index.html` のみ（`925,873 bytes` / `904.2 KB` / `960行`）
- **アーキテクチャ**:
  - 外部ライブラリ・CDN・API通信を一切使わない **100%オフライン動作の単一HTMLファイル**（CSS / JS / データ / 画像すべてインライン）。
  - Minecraft Wiki から取得した公式画像 **361/361件** を Base64 PNG（`data:image/png;base64,...`）として埋め込み済み。
  - 画像表示方針（`imgKind`）:
    - `pixel`（武器90 / 防具168 / タリスマン28 / エンチャント本32）: `image-rendering: pixelated;` でドットを鮮明に表示。
    - `smooth`（アーティファクト43）: Wiki の 96px 公式 `gear icon` PNG を滑らかに表示。

## 3. 収録データ・スキーマ仕様

`index.html` 内の `const DATA = { items: [...], builds: [...] };` に全データが格納されています。

### 件数内訳（合計 361アイテム + 最強ビルド 6種）

| `cat` | 日本語タブ名 | 件数 | IDプレフィックス | 備考 |
| --- | --- | ---: | --- | --- |
| `weapon` | 武器 | 90 | `w_1` 〜 `w_90` | 近接68（通常34/ユニーク34）、遠距離22（通常11/ユニーク11）。DLC『The Humblers Awaken』10種含む |
| `armor` | 防具 | 168 | `a_1` 〜 `a_168` | 42セット × 4部位（頭/胴/脚/足）。通常21セット（うちDLC2）、ユニーク21セット（うちDLC2） |
| `artifact` | アーティファクト | 43 | `af_1` 〜 `af_43` | 本編40 / DLC3。継続消費型3種は `20/秒`・`15/秒` 表記 |
| `talisman` | タリスマン | 28 | `t_1` 〜 `t_28` | 通常 / 隠し / 召喚 / DLC |
| `enchantment` | エンチャント本 | 32 | `e_1` 〜 `e_32` | 強化ランク I/II/III・発動条件・本の入手先付き |
| `builds` | 最強ビルド | 6 | — | AppMedia掲載ビルド（各装備チップクリックで詳細モーダルへ遷移） |

- `rec: true`（`★` reochin.com おすすめ）: **88件**
- `am`（`◎` / `Sランク` AppMedia 高評価）: **42件**

### 各カテゴリのオブジェクトキー

- **weapon**: `id`, `cat`, `sub`（近接/遠距離）, `name`, `en`, `rarity`, `base`, `weight`, `combo`, `dps`, `dpsNum`, `rec`, `am`, `effect`, `source`, `url`, `img`, `imgKind`
- **armor**: `id`, `cat`, `sub`（頭/胴/脚/足）, `name`, `en`（`SetName (Helmet/Chestplate/Leggings/Boots)` 形式）, `rarity`, `setName`, `base`, `weight`, `archetype`, `rec`, `am`, `effect`, `source`, `url`, `img`, `imgKind`
- **artifact**: `id`, `cat`, `sub`（矢筒/攻撃型/その他）, `name`, `en`, `rarity`, `dlc`, `cd`, `cdNum`, `soul`, `soulNum`, `element`, `rec`, `am`, `effect`, `source`, `url`, `img`, `imgKind`
- **talisman**: `id`, `cat`, `sub`（通常/隠し/召喚/DLC）, `name`, `en`, `rarity`, `rec`, `am`, `effect`, `source`, `url`, `img`, `imgKind`
- **enchantment**: `id`, `cat`, `sub`（付与対象）, `name`, `en`, `rarity`, `trigger`, `rec`, `am`, `effect`, `ranks`, `source`, `url`, `img`, `imgKind`
- **builds**: `name`, `weapon1`, `weapon2`, `artifacts`, `head`, `chest`, `legs`, `feet`, `talismans`, `note`, `url`

## 4. 実装済み機能・状態管理

- **リアルタイム横断検索**: 日本語名 / 英語名 / ベース装備 / セット名 / 重量 / アーキタイプ / 属性 / 発動条件 / 効果 / 強化ランク / 入手先を対象。`/` キーでフォーカス、`Esc` でモーダル閉じ・検索クリア。
- **カテゴリタブ**: `すべて` / `武器` / `防具` / `アーティファクト` / `タリスマン` / `エンチャント本` / `最強ビルド`
- **絞り込み**: 動的サブ区分セレクト、レア度・DLC区分セレクト、`★ reochinおすすめ` トグル、`◎ AppMedia高評価` トグル、所持フィルタ（すべて / 所持済 / 未所持）、条件リセット。
- **並び替え**: おすすめ・標準順 / 名前順（あいうえお）/ 英語名順（A-Z）/ DPS降順 / CD昇順 / ソウル消費昇順。
- **表示切替**: カードグリッド表示 ⇄ コンパクトテーブル表示。
- **アイテム詳細モーダル**: 拡大画像、全スペック、効果、強化ランク（エンチャント）、入手先・クエスト報酬、参照ソースリンク、所持状況トグル。
- **最強ビルドタブ**: 装備名を `/` で分割し、一致アイテムにはWiki画像付きチップを表示。クリックすると該当アイテムの詳細モーダルが開く。
- **所持状況の永続化**:
  - `localStorage` キー: **`mcd2_owned_v1`**（保存形式: `["w_1", "a_3", ...]` の JSON 配列、`try/catch` ラップ済み）
  - JSONエクスポート（`mcd2_owned_backup.json`）/ JSONインポート機能あり。
- **UIテーマ**: ダーク・オブシディアン基調（CSS変数: `--bg: #0f1117`, `--emerald: #34d399`, `--gold: #fbbf24`, `--amethyst: #c084fc`, `--cyan: #38bdf8`, `--rose: #fb7185`）。

## 5. データ出典・照合済みルール

- **対象バージョン**: Minecraft Dungeons II **Build 1.2.2.0**（DLC『The Humblers Awaken』含む）
- **参照元**:
  - Minecraft Wiki: `Dungeons II:Weapon`, `Dungeons II:Armor`, `Dungeons II:Artifact`, `Dungeons II:Enchantment`, `Dungeons II:Talisman`
  - MetaBot.GG: `https://metabot.gg/ja_JP/minecraft-dungeons-2/`（武器・防具セット・ユニーク・アーティファクト・タリスマン・エンチャント）
  - reochin.com: `https://reochin.com/minecraft-dungeons-2-equipment-guide/`（`★` 印の根拠）
  - AppMedia: 武器・防具・タリスマン・AF・エンチャント本・最強ビルド記事（`◎` 印・ビルドの根拠）
- **集計外（フッター注記のみ）**:
  - 入手不可武器（2種）: `Twinblade` / `Tornado Blade`
  - ユニーク固有エンチャント（本のドロップなし・2種）: 霊血ブラスト（`Ichor Blast` / スペクトラルスピア固有）、プライムエンチャント（`Primed Enchantment` / プライム・エンチャンターのガントレット固有）
  - 入手不可エンチャント（2種）: `Critical Rampage` / `Mage's Familiar`
- **修正済みの既知ポイント**:
  - `レッドストーンレッカー`（`Redstone Wrecker`）は一部記事で遠距離扱いだが、実データ上は近接・重量（ベース `粉砕棒`、DPS 27.9、コンボ1）。
  - `シールドスマイト`（`Shielding Smite`）の付与対象は `武器共通`、`ボトムレスブリュー`（`Bottomless Brew`）は `防具（胴専用）`。
  - DLC通常防具2セット（`Burrow Bruiser` / `Souldancer`）およびDLC武器10種は `(DLC)` 表記に統一済み。

## 6. Antigravity での開発・編集時の注意点

1. **Base64データ行の扱い**: `const DATA = {...};` の1行が約860 KBあります。エディタやLLMが `index.html` 全体をそのまま読み書きするとトークン上限や動作遅延の原因になるため、**最初に `scripts/extract_data.py` 等で `data.json` と `images/`（または `template.html`）へ分離し、ビルドスクリプトで単一 `index.html` を再生成する構成**に整理してから開発を進めることを推奨します。
2. **所持データ互換性の維持**: `localStorage` キー `mcd2_owned_v1` および各アイテムの `id`（`w_1` 等）は変更しないでください。変更する場合はマイグレーション処理を必ず実装してください。
3. **GitHub Pages デプロイ**: `main` ブランチのルートにある `index.html` を更新してプッシュするだけで `https://kurukuru555.github.io/mcd2-itempedia/` に自動反映されます。

## 7. 今後の拡張アイデア

- **構成のモジュール化**: `src/template.html` + `src/data/items.json` + `src/data/builds.json` + `build.py` に分割し、編集・差分管理をしやすくする。
- **PWA対応**: `manifest.json` と `sw.js` を追加し、スマホのホーム画面から完全オフライン＆アプリUIで起動できるようにする。
- **スプレッドシート連携**: Google スプレッドシートからのCSV/XLSXエクスポートを `data.json` へ変換する同期スクリプトを作る。
- **データ補完**:
  - 防具168件の `en` フィールドを「セット名 (部位)」から各パーツ固有の公式英語名へ更新。
  - タリスマン28件の入手クエスト名を日本語公式表記・英語名でさらに補完。
- **新機能案**:
  - **カスタムビルド作成＆共有**（URLハッシュやJSONで自分の装備構成を保存）
  - **周回エリア別フィルタ**（例：「遠吠えの森」「シフト」「ディープダーク」でドロップ品を逆引き）
  - **入手済みチェックとビルド完成度の連動**（最強ビルド各カードの「揃っている部位数 ○/○」表示）
  - **比較トレイ**（武器2〜3本の DPS・コンボ・固有効果を横並び比較）

## 8. Antigravity 初回プロンプト例（コピペ用）

```text
このリポジトリ（Kurukuru555/mcd2-itempedia）はマイクラダンジョンズ2の全361アイテム＋最強ビルド6種を収録した単一HTML図鑑（GitHub Pages公開中）です。
まず HANDOVER.md を読んで構成と制約を把握してください。

最初の作業として、index.html に直書きされている Base64 画像付き JSON データ（const DATA = ...）を壊さずに
1) src/data/items.json と src/data/builds.json（＋ src/template.html）に分離し、
2) build.py を実行して元の index.html と同一動作の単一HTMLを生成できる構成に整えてください。
※ localStorage キー `mcd2_owned_v1` と各アイテムの `id` は絶対に維持してください。
完了後、動作確認ができたら git diff の要点を教えてください。
```
