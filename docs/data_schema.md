# データスキーマ定義

## 1. 企業データスキーマ（Companies テーブル）

| カラム名 | データ型 | 必須 | 説明 |
|---------|--------|------|------|
| id | INTEGER | Yes | プライマリキー（自動採番） |
| company_name | VARCHAR(255) | Yes | 企業名 |
| representative | VARCHAR(255) | No | 代表者名 |
| founding_year | INTEGER | No | 創業年 |
| employee_count | INTEGER | No | 従業員数 |
| capital | VARCHAR(100) | No | 資本金（文字列） |
| region | VARCHAR(50) | Yes | 地域（北海道、東北、関東、中部、近畿、中国、四国、九州） |
| prefecture | VARCHAR(50) | Yes | 都道府県（東京都、大阪府等） |
| industry_major | VARCHAR(100) | Yes | 産業大分類 |
| industry_minor | VARCHAR(100) | No | 産業中分類 |
| created_at | TIMESTAMP | Yes | 作成日時 |
| updated_at | TIMESTAMP | Yes | 更新日時 |

## 2. 事業計画スキーマ（BusinessPlans テーブル）

| カラム名 | データ型 | 必須 | 説明 |
|---------|--------|------|------|
| id | INTEGER | Yes | プライマリキー（自動採番） |
| company_id | INTEGER | Yes | 企業ID（外部キー） |
| plan_title | VARCHAR(255) | Yes | 事業計画タイトル |
| plan_description | TEXT | No | 事業計画の説明 |
| classification_type | VARCHAR(100) | Yes | 分類種別（自動判定） |
| asset_light | BOOLEAN | No | 無在庫・軽資産モデルか |
| is_platform | BOOLEAN | No | プラットフォーム型か |
| requires_human_labor | BOOLEAN | No | 人的労働が必要か |
| ai_applicable | BOOLEAN | No | AI適用可能か |
| subsidy_amount | INTEGER | No | 補助金額（円） |
| total_investment | INTEGER | No | 総投資額（円） |
| adopted_round | INTEGER | No | 採択回数（第何回公募か） |
| adopted_date | TIMESTAMP | No | 採択日 |
| business_start_date | TIMESTAMP | No | 事業開始予定日 |
| business_end_date | TIMESTAMP | No | 事業終了予定日 |
| expected_outcomes | TEXT | No | 期待成果（カンマ区切り） |
| innovation_score | FLOAT | No | 革新性スコア（0-100） |
| feasibility_score | FLOAT | No | 実現性スコア（0-100） |
| success_probability | FLOAT | No | 成功確度（0-100） |
| created_at | TIMESTAMP | Yes | 作成日時 |
| updated_at | TIMESTAMP | Yes | 更新日時 |

## 3. 課題マスタスキーマ（Challenges テーブル）

| カラム名 | データ型 | 必須 | 説明 |
|---------|--------|------|------|
| id | INTEGER | Yes | プライマリキー（自動採番） |
| challenge_name | VARCHAR(255) | Yes | 課題名（20課題のいずれか） |
| challenge_description | TEXT | No | 課題の詳細説明 |
| impact_year | INTEGER | Yes | 影響時期（2026、2027等） |
| impact_quarter | INTEGER | Yes | 影響四半期（1-4） |
| perspective | VARCHAR(50) | Yes | 視点（人、もの、金） |
| category | VARCHAR(100) | Yes | カテゴリ（課題の分類） |
| ai_solvable | BOOLEAN | Yes | AI解決可能か |
| ai_solution_type | VARCHAR(100) | No | AI解決方法 |
| is_regulatory | BOOLEAN | Yes | 規制・制度関連か |
| response_cost_min | INTEGER | No | 最小対応コスト（円） |
| response_cost_max | INTEGER | No | 最大対応コスト（円） |
| created_at | TIMESTAMP | Yes | 作成日時 |
| updated_at | TIMESTAMP | Yes | 更新日時 |

## 4. 企業課題関連スキーマ（CompanyChallenges テーブル）

| カラム名 | データ型 | 必須 | 説明 |
|---------|--------|------|------|
| id | INTEGER | Yes | プライマリキー（自動採番） |
| company_id | INTEGER | Yes | 企業ID（外部キー） |
| challenge_id | INTEGER | Yes | 課題ID（外部キー） |
| impact_severity | INTEGER | Yes | 影響度（1-10） |
| response_difficulty | INTEGER | Yes | 対応難度（1-10） |
| is_addressed | BOOLEAN | Yes | 対応済みか |
| response_status | VARCHAR(50) | No | 対応状況（未対応、準備中、対応済み） |
| response_date | TIMESTAMP | No | 対応予定日 |
| estimated_cost | INTEGER | No | 想定対応コスト（円） |
| notes | TEXT | No | メモ |
| created_at | TIMESTAMP | Yes | 作成日時 |
| updated_at | TIMESTAMP | Yes | 更新日時 |

## インポート用CSVフォーマット

### 企業・事業計画一括インポート

以下のカラムを持つCSVファイルをアップロードします。

```
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
```

#### サンプルデータ

```csv
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
株式会社A,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器製造,AI導入による品質検査自動化,AI画像認識技術を用いた不良品検出システムの構築。従来は人手で品質検査を行っていたが、AIにより自動化する。,50000000,80000000,13,"品質向上,業務効率化,省人化"
株式会社B,鈴木花子,2005,100,1億円,大阪,大阪府,卸売業,食品卸売,食品リユースプラットフォーム構築,飲食店の余剰食材をマッチングするプラットフォーム。廃棄食材の削減と新規顧客確保を両立。,60000000,100000000,13,"環境対応,廃棄削減,新規事業"
株式会社C,佐藤次郎,2015,30,3000万円,福岡,福岡県,情報通信業,ソフトウェア開発,クラウドERPシステムの開発,従来のオンプレミスERP市場に対して、クラウドベースの低コストERPを提供する新規事業。,40000000,60000000,12,"DX推進,市場開拓"
```

#### カラム説明

| カラム | 説明 | 例 |
|-------|------|-----|
| company_name | 企業名 | 株式会社A |
| representative | 代表者名 | 山田太郎 |
| founding_year | 創業年 | 2010 |
| employee_count | 従業員数 | 50 |
| capital | 資本金 | 5000万円 |
| region | 地域 | 関東 |
| prefecture | 都道府県 | 東京都 |
| industry_major | 産業大分類 | 製造業 |
| industry_minor | 産業中分類 | 電子機器製造 |
| plan_title | 事業計画タイトル | AI導入による品質検査自動化 |
| plan_description | 事業計画の詳細説明 | （説明文） |
| subsidy_amount | 補助金額（円） | 50000000 |
| total_investment | 総投資額（円） | 80000000 |
| adopted_round | 採択回数 | 13 |
| expected_outcomes | 期待成果（カンマ区切り） | 品質向上,業務効率化,省人化 |

## 地域定義

```
北海道: 北海道
東北: 青森県、岩手県、宮城県、秋田県、山形県、福島県
関東: 茨城県、栃木県、群馬県、埼玉県、千葉県、東京都、神奈川県、新潟県、山梨県、長野県、静岡県
中部: 富山県、石川県、岐阜県、愛知県、三重県
近畿: 福井県、滋賀県、京都府、大阪府、兵庫県、奈良県、和歌山県
中国: 鳥取県、島根県、岡山県、広島県、山口県
四国: 徳島県、香川県、愛媛県、高知県
九州: 福岡県、佐賀県、長崎県、熊本県、大分県、宮崎県、鹿児島県
沖縄: 沖縄県
```

## 産業大分類（日本標準産業分類）

```
A: 農業、林業
B: 漁業
C: 鉱業、採石業、砂利採取業
D: 建設業
E: 製造業
F: 電気・ガス・熱供給・水道業
G: 情報通信業
H: 運輸業、郵便業
I: 卸売業、小売業
J: 金融業、保険業
K: 不動産業、物品賃貸業
L: 学術研究、専門・技術サービス業
M: 宿泊業、飲食サービス業
N: 生活関連サービス業、娯楽業
O: 教育、学習支援業
P: 医療、福祉
Q: サービス業（他に分類されないもの）
```

## 自動分類ロジック

事業計画がアップロードされた時点で、`plan_title`と`plan_description`を以下のルールで自動分類します。

### キーワードマッチング

各分類には対応キーワードが設定されており、テキストに含まれるキーワード数でスコアを計算します。

### スコアリング

```
基本スコア = キーワードマッチ数 × 1.0

ボーナス（構造的特性）：
- asset_light = True → circular: +3.0, platform: +2.0
- requires_human_labor = False → automation: +4.0
- ai_applicable = True → automation: +3.0, dx: +2.0

最高スコアの分類を選択
スコアが0の場合 → デフォルト分類（expansion）
```

### 成功確度スコア

成功確度は各分類のスコア（0-100）の最高値を使用します。

---

**注**: このドキュメントは参考です。実装時には実際のデータ仕様に合わせてカスタマイズしてください。
