# 事業戦略分析プラットフォーム 実装ガイド

## 概要

このプロジェクトは、事業再構築補助金に採択された企業の事業計画を分析し、以下の目的を実現します。

1. **勝てる事業パターンの構造化** - 1000社以上のデータから6分類に整理し、勝ちやすいパターンを抽出
2. **地域・産業別分析** - 地域特性と産業特性における成功パターンの可視化
3. **2026年・2027年問題への対応** - 企業が直面する課題を20視点でランキング化し、AI解決可能性を判定

## プロジェクト構成

```
business-analysis/
├── backend/                    # FastAPIバックエンド
│   ├── app/
│   │   ├── main.py            # APIエントリーポイント
│   │   ├── models/            # SQLAlchemyモデル
│   │   ├── schemas/           # Pydanticスキーマ
│   │   ├── services/          # ビジネスロジック
│   │   └── database/          # DB接続管理
│   └── requirements.txt
├── frontend/                   # Reactフロントエンド
│   ├── src/
│   │   ├── components/        # UIコンポーネント
│   │   └── services/          # APIクライアント
│   └── package.json
├── docker-compose.yml         # 開発環境構築
└── docs/                       # ドキュメント
```

## セットアップ手順

### 前提条件

- Docker & Docker Compose がインストール済みであること
- Node.js 18+ （ローカル開発時）
- Python 3.11+ （ローカル開発時）
- PostgreSQL 15 （ローカル開発時）

### 手順1：クローン＆環境構築

```bash
# プロジェクトをクローン
git clone <repository_url>
cd business-analysis

# 環境変数ファイルを作成
cp .env.example .env
```

### 手順2：Docker環境で起動（推奨）

```bash
# イメージをビルドして起動
docker-compose up -d

# 初回はデータベーステーブルが自動作成されます
# ログを確認
docker-compose logs -f backend
```

アクセスポイント：
- フロントエンド: http://localhost:3000
- バックエンド API: http://localhost:8000/docs （Swagger UI）
- データベース: localhost:5432

### 手順3：ローカル開発環境での起動

#### バックエンド

```bash
cd backend

# 仮想環境を作成
python -m venv venv
source venv/bin/activate  # Windowsの場合: venv\Scripts\activate

# 依存パッケージをインストール
pip install -r requirements.txt

# 環境変数を設定
export DATABASE_URL=postgresql://user:password@localhost:5432/business_analysis
export ENVIRONMENT=development

# APIを起動
python -m uvicorn app.main:app --reload
```

#### フロントエンド

```bash
cd frontend

# パッケージをインストール
npm install

# 開発サーバーを起動
npm start
```

## データインポート手順

### CSVファイルの形式

企業データをアップロードするため、以下の形式のCSVファイルを準備してください。

```csv
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
会社A,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器製造,AI導入による品質検査自動化,AI画像認識技術を用いた不良品検出システムの構築,50000000,80000000,13,"品質向上,業務効率化,省人化"
```

### アップロード手順

```bash
# cURLを使用してアップロード
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@companies.csv"
```

または、フロントエンドのダッシュボードから直接アップロードできます（実装時に追加）。

## 6分類システムの詳細

### 分類定義と特性

#### 1. プラットフォーム型
- **定義**: 複数のステークホルダーを仲介し、ネットワーク効果を活用する事業モデル
- **成功要因**: ネットワーク効果、スケーラビリティ、手数料モデルの最適化
- **リスク**: 需給バランスの維持、規制対応
- **AI活用**: マッチングアルゴリズム、推薦エンジン

#### 2. リユース・循環型
- **定義**: 既存の廃棄物・未利用資源を新たな価値に変換する事業
- **成功要因**: 環境意識の高さ、顧客教育、サプライチェーン構築
- **リスク**: 品質管理、関連法規制への対応
- **AI活用**: 需要予測、在庫最適化、品質管理

#### 3. 自動化・省人化
- **定義**: AI・RPA・IoTなどを活用して業務を自動化し人員を削減する事業
- **成功要因**: 技術選択の適切さ、ROI計算、導入スピード
- **リスク**: 技術陳腐化、人員調整の問題
- **AI活用**: RPA、プロセス最適化、予測AI

#### 4. DX・デジタル化
- **定義**: 既存業務をデジタル化・可視化し、新たな価値を創出する事業
- **成功要因**: ユーザー教育、段階的導入、データ活用の徹底
- **リスク**: 変革抵抗、システム統合の複雑性
- **AI活用**: データ分析、BI、学習システム

#### 5. 多角化・事業拡大
- **定義**: 新規市場開拓や既存事業領域の拡大を狙う事業
- **成功要因**: 市場調査の精度、資金確保、人材確保
- **リスク**: 市場への不適応、競争激化
- **AI活用**: 市場データ分析、トレンド予測

#### 6. ニッチ化・高付加価値化
- **定義**: 特定層に絞った高付加価値製品・サービスを提供する事業
- **成功要因**: ターゲット層の明確化、ブランド構築、品質維持
- **リスク**: 市場規模の限定性、競争力維持
- **AI活用**: ターゲット分析、カスタマイズ最適化

## 2026年・2027年問題の20視点

### 人（7視点）

1. **人材不足・採用困難**
   - 少子化による人口減、転職市場の活発化
   - AI解決: 採用管理システム、人材マッチングAI

2. **スキル不足・育成困難**
   - デジタルスキル・新技術習得の遅れ
   - AI解決: AI教育プラットフォーム、適応学習

3. **給与・人件費上昇**
   - 最低賃金上昇、有給休暇取得義務化
   - AI解決: ×（構造的課題）

4. **離職・定着困難**
   - エンゲージメント低下、キャリア開発要望
   - AI解決: 従業員分析、離職予測

5. **組織文化変革**
   - リモート勤務、多様性への対応
   - AI解決: エンゲージメント測定、コミュニケーション支援

6. **リーダーシップ不足**
   - 経営層の世代交代、後継者育成
   - AI解決: ×（人的資質が必要）

7. **働き方改革対応**
   - 同一労働同一賃金、36協定対応
   - AI解決: 勤務管理システム、シフト最適化

### もの（7視点）

8. **サプライチェーン混乱**
   - 地政学リスク、気候変動による調達難
   - AI解決: 需要予測、在庫最適化

9. **在庫管理・廃棄**
   - 需要変動への対応、廃棄コスト増加
   - AI解決: 需要予測AI、在庫最適化

10. **品質基準引き上げ**
    - 消費者ニーズ高度化、規制強化
    - AI解決: 品質検査自動化、欠陥予測

11. **環境規制対応**
    - カーボンニュートラル、廃棄物削減
    - AI解決: エネルギー管理、排出量追跡

12. **製品開発速度**
    - 市場変化への対応スピード加速要求
    - AI解決: 市場データ分析、トレンド予測

13. **生産能力限界**
    - 需要増加への対応、設備投資
    - AI解決: ×（物理的制約が強い）

14. **物流コスト上昇**
    - 燃料費・運賃上昇、ドライバー不足
    - AI解決: ルート最適化、配車管理

### 金（6視点）

15. **資金調達困難**
    - 金利上昇、投資家心理の変化
    - AI解決: ×（外部環境因）

16. **キャッシュフロー悪化**
    - 売上変動、支払期間の短縮化
    - AI解決: CF予測、資金計画最適化

17. **投資コスト増加**
    - 設備・システム投資の増加
    - AI解決: ROI分析、投資配分最適化

18. **利益率低下**
    - 競争激化、コスト上昇圧力
    - AI解決: 価格最適化、コスト分析

19. **返済負担**
    - 補助金返却、ローン返済開始
    - AI解決: ×（金銭的義務が固定）

20. **税務・コンプライアンス**
    - インボイス、ESG報告、サイバー保険義務化
    - AI解決: コンプライアンス自動化、監査AI

## APIリファレンス

### 企業データAPI

#### POST /api/companies/bulk-upload
CSVファイルで企業データを一括アップロード

リクエスト:
```
multipart/form-data: file (CSV)
```

レスポンス:
```json
{
  "status": "success",
  "companies_created": 150,
  "plans_created": 150,
  "errors": []
}
```

#### GET /api/companies
企業一覧を取得（フィルタ対応）

パラメータ:
- `skip`: 0 (スキップ件数)
- `limit`: 100 (取得件数)
- `region`: 関東 (地域フィルタ)
- `industry`: 製造業 (産業フィルタ)

### 分析API

#### GET /api/analysis/regional
地域別分析を実行

#### GET /api/analysis/industry
産業別分析を実行

#### GET /api/analysis/classification
分類別統計を取得

#### GET /api/dashboard/summary
ダッシュボード概要サマリー

### 課題ランキングAPI

#### GET /api/challenges/ranking
課題をインパクト度でランキング

#### GET /api/challenges/ai-solvable
AI解決可能な課題をサマリー

#### GET /api/challenges/implementation-roadmap
AI導入ロードマップを取得

## カスタマイズガイド

### 分類ルールの変更

`backend/app/services/classification_service.py`の`KEYWORDS`辞書を編集して、キーワード判定ロジックをカスタマイズできます。

```python
KEYWORDS = {
    "platform": [
        "プラットフォーム", "マッチング", ...
    ],
    # ... 他の分類
}
```

### 課題の追加

`backend/app/services/challenge_ranking_service.py`の`CHALLENGE_DETAILS`辞書に新しい課題を追加します。

```python
CHALLENGE_DETAILS = {
    "新しい課題名": {
        "year": 2026,
        "quarter": 1,
        "description": "課題の説明",
        "ai_solvable": True/False,
        "ai_solution": "解決方法"
    },
    # ... 他の課題
}
```

## トラブルシューティング

### データベース接続エラー

```bash
# PostgreSQL接続確認
psql -h localhost -U business_user -d business_analysis

# Dockerコンテナのログを確認
docker-compose logs postgres
```

### APIが起動しない

```bash
# バックエンドログを確認
docker-compose logs backend

# ポート競合を確認
lsof -i :8000
```

### フロントエンドが表示されない

```bash
# Reactのログを確認
docker-compose logs frontend

# キャッシュをクリア
rm -rf node_modules package-lock.json
npm install
```

## パフォーマンス最適化

### クエリの最適化

大規模データセットを扱う場合は、以下の指標でクエリをインデックス化してください：

- `companies.region` - 地域別分析で頻繁に使用
- `companies.industry_major` - 産業別分析で頻繁に使用
- `business_plans.classification_type` - 分類別分析で頻繁に使用
- `company_challenges.impact_severity` - ランキング計算で使用

### キャッシング戦略

分析結果は計算量が多いため、Redis等でキャッシュすることを推奨します。

```python
# バックエンド例
from functools import lru_cache

@lru_cache(maxsize=128)
def get_regional_analysis(db):
    # 分析処理
    pass
```

## 今後の拡張機能

1. **リアルタイム更新** - Websocket経由でデータをストリーミング
2. **詳細なシナリオ分析** - 「もし○○だったら」という条件付き分析
3. **AI予測モデル** - 企業の成長予測、失敗リスク判定
4. **ベンチマーク機能** - 自社と同業種企業との比較
5. **カスタム課題作成** - ユーザー独自の課題定義と分析

## サポート・質問

困ったことがあれば、ドキュメントの該当セクションを確認してください。

---

**最終更新**: 2024年1月
**バージョン**: 1.0.0
