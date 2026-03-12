# クイックスタートガイド

## 5分で開始する

### ステップ1：環境準備（1分）

```bash
# プロジェクトクローン
git clone <repository_url>
cd business-analysis

# 環境ファイルをコピー
cp .env.example .env
```

### ステップ2：Docker起動（2分）

```bash
# すべてのサービスを起動
docker-compose up -d

# 起動確認（2-3分待機）
docker-compose ps
```

### ステップ3：ブラウザで確認（2分）

- **ダッシュボード**: http://localhost:3000
- **API仕様書**: http://localhost:8000/docs

## データのインポート

### サンプルデータで試す

```bash
# サンプルCSVを作成
cat > sample_companies.csv << 'EOF'
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
株式会社テックA,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器,AI品質検査システム,画像認識によるAI検査自動化,50000000,80000000,13,"品質向上,省人化"
株式会社テックB,鈴木花子,2005,100,1億円,関東,神奈川県,製造業,機械,ロボット導入による自動化,産業用ロボットの導入と運用,60000000,100000000,13,"効率化,安全性"
株式会社グリーンC,佐藤次郎,2015,30,3000万円,関西,大阪府,リサイクル,廃棄物処理,食品廃棄物のリサイクルプラットフォーム,40000000,60000000,12,"環境対応,廃棄削減"
EOF

# アップロード
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@sample_companies.csv"
```

## よく使うAPI

### 1. ダッシュボード概要を取得

```bash
curl http://localhost:8000/api/dashboard/summary | jq
```

### 2. 地域別分析

```bash
curl http://localhost:8000/api/analysis/regional | jq
```

### 3. 課題ランキングを取得

```bash
curl http://localhost:8000/api/challenges/ranking | jq '.[0:5]'  # TOP 5
```

### 4. AI解決可能な課題

```bash
curl http://localhost:8000/api/challenges/ai-solvable | jq
```

## トラブル対応

### ポート競合エラー

```bash
# ポート使用状況確認
lsof -i :3000   # フロント
lsof -i :8000   # バック
lsof -i :5432   # DB

# 別のポートで起動
docker-compose down
# docker-compose.ymlのports番号を変更
nano docker-compose.yml
docker-compose up -d
```

### DBに接続できない

```bash
# Postgresログを確認
docker-compose logs postgres

# DB再初期化
docker-compose down
docker volume rm business-analysis_postgres_data
docker-compose up -d
```

### フロントが表示されない

```bash
# ブラウザキャッシュをクリア
# Ctrl+Shift+Delete（Windows）/ Cmd+Shift+Delete（Mac）

# またはコンテナ再起動
docker-compose restart frontend
```

## 開発時の注意点

### ファイル修正後の再ロード

- **バックエンド**: `--reload`フラグで自動リロード
- **フロントエンド**: ファイル保存で自動リロード
- **DB設定変更**: `docker-compose down && docker-compose up`で再起動

### ログの確認

```bash
# 全体ログ
docker-compose logs -f

# サービス別
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

## 主要な分析結果の見方

### 分類別分析の読み方

```json
{
  "classification_type": "プラットフォーム型",
  "count": 150,                    // この分類の企業数
  "percentage": 12.5,              // 全体に占める割合
  "avg_subsidy": 60000000,        // 平均補助金額
  "avg_success_probability": 75,   // 平均成功確度
  "regions": {                     // 地域別内訳
    "関東": 50,
    "関西": 40,
    ...
  },
  "industries": {                  // 産業別内訳
    "製造業": 80,
    "情報通信業": 50,
    ...
  }
}
```

### 課題ランキングの見方

```json
{
  "rank": 1,                              // 優先順位
  "challenge_name": "人材不足・採用困難",
  "perspective": "人",                    // 視点（人/もの/金）
  "affected_companies": 450,              // 影響を受ける企業数
  "avg_impact_severity": 7.5,            // 平均影響度（1-10）
  "avg_response_difficulty": 6.8,        // 平均対応難度（1-10）
  "overall_impact_score": 180.5,         // 総合インパクト度
  "ai_solvable": true,                   // AI解決可能か
  "ai_solution_type": "採用管理システム", // 解決方法
  "priority_level": "High"                // 優先度
}
```

## 次のステップ

### 1. 実際のデータをインポート

`docs/data_schema.md`を参照して、CSVフォーマットに合わせたデータを準備してください。

```bash
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@your_actual_data.csv"
```

### 2. ダッシュボードをカスタマイズ

`frontend/src/components/Dashboard.tsx`を編集して、特定の視点に特化したビューを追加できます。

### 3. 分析ロジックの調整

`backend/app/services/`のサービスファイルで、分類ルールや課題定義をカスタマイズできます。

### 4. AI導入計画の立案

`/api/challenges/implementation-roadmap`から得られたロードマップに基づいて、実装計画を策定します。

## 参考資料

- **詳細ガイド**: `docs/implementation_guide.md`
- **データスキーマ**: `docs/data_schema.md`
- **API仕様**: http://localhost:8000/docs (Swagger UI)

---

**問題が発生した場合は、`docs/implementation_guide.md`のトラブルシューティングセクションを参照してください。**
