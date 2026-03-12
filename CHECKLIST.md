# 事業戦略分析プラットフォーム 実装チェックリスト

## 📋 実装全体スケジュール

| フェーズ | 所要時間 | タスク | 優先度 |
|---------|---------|-------|-------|
| 前提条件 | 5分 | Docker/Git インストール確認 | ★★★ |
| ステップ1-5 | 30分 | ファイル作成 + Docker起動 | ★★★ |
| ステップ6-8 | 15分 | 動作確認 + サンプルデータ | ★★★ |
| ステップ9-10 | 30分 | 実データ準備 + 本運用 | ★★ |
| **合計** | **80分** | **フル稼働** | - |

---

## ✅ 前提条件チェック

### インストール済み環境

- [ ] Docker 20.10以上がインストール済み
  ```bash
  docker --version
  # Docker version 20.10.12 以上
  ```

- [ ] Docker Compose 2.0以上がインストール済み
  ```bash
  docker-compose --version
  # Docker Compose version 2.0.1 以上
  ```

- [ ] Git 2.30以上がインストール済み（オプション）
  ```bash
  git --version
  # git version 2.30 以上
  ```

- [ ] メモリ4GB以上（推奨8GB）
- [ ] ディスク容量5GB以上
- [ ] インターネット接続可能（イメージダウンロード用）

### OS確認

- [ ] Windows 10/11 (WSL2 推奨)
- [ ] macOS 10.15以上
- [ ] Linux (Ubuntu 20.04以上)

---

## 📁 ファイル作成チェック

### バックエンド（7ファイル）

- [ ] `backend/app/__init__.py` - 初期化ファイル
- [ ] `backend/app/main.py` - FastAPI メイン (300行)
  - POST /api/companies/bulk-upload ✓
  - GET /api/companies ✓
  - GET /api/analysis/* ✓
  - GET /api/dashboard/summary ✓
  - GET /api/challenges/* ✓

- [ ] `backend/app/models/business.py` - SQLAlchemy モデル (150行)
  - Company テーブル ✓
  - BusinessPlan テーブル ✓
  - Challenge テーブル ✓
  - CompanyChallenge テーブル ✓

- [ ] `backend/app/schemas/business_schema.py` - Pydantic スキーマ (250行)
  - CompanyCreate/Response ✓
  - BusinessPlanCreate/Response ✓
  - ChallengeRankingItem ✓
  - DashboardSummary ✓

- [ ] `backend/app/services/classification_service.py` - 6分類エンジン (200行)
  - キーワード辞書（6分類×50-100個） ✓
  - スコアリングロジック ✓
  - 自動分類機能 ✓

- [ ] `backend/app/services/analysis_service.py` - 分析エンジン (250行)
  - 地域別分析（8地域） ✓
  - 産業別分析（18業種） ✓
  - 分類別統計 ✓
  - 勝利パターン抽出 ✓

- [ ] `backend/app/services/challenge_ranking_service.py` - 課題ランキング (350行)
  - 20視点の課題定義 ✓
  - インパクト度スコア計算 ✓
  - AI解決可能性判定 ✓
  - ロードマップ生成 ✓

- [ ] `backend/app/database/db.py` - DB接続管理 (100行)
  - PostgreSQL 接続文字列 ✓
  - SessionLocal ファクトリ ✓
  - テーブル初期化機能 ✓

- [ ] `requirements.txt` - Python 依存パッケージ
  - fastapi, uvicorn ✓
  - sqlalchemy, pydantic ✓
  - pandas, numpy, scikit-learn ✓
  - その他（計16個） ✓

### フロントエンド（5ファイル）

- [ ] `frontend/package.json` - npm 設定
  - React 18, TypeScript ✓
  - Axios 設定 ✓
  - scripts (start, build, test) ✓

- [ ] `frontend/tsconfig.json` - TypeScript 設定
  - ES2020 target ✓
  - strict mode 有効 ✓

- [ ] `frontend/src/components/Dashboard.tsx` - ダッシュボード (400行)
  - OverviewSection ✓
  - ClassificationSection ✓
  - RegionalSection ✓
  - IndustrySection ✓
  - ChallengesSection ✓

- [ ] `frontend/src/components/Dashboard.css` - スタイリング (350行)
  - レスポンシブデザイン ✓
  - グリッドレイアウト ✓
  - テーブルスタイル ✓

- [ ] `frontend/public/index.html` - HTML エントリーポイント
  - <!DOCTYPE html> ✓
  - <div id="root"></div> ✓

### インフラ（5ファイル）

- [ ] `docker-compose.yml` - 3つのサービス定義
  - PostgreSQL 15 (Alpine) ✓
  - FastAPI バックエンド ✓
  - React フロントエンド ✓
  - ネットワーク・ボリューム設定 ✓
  - ヘルスチェック設定 ✓

- [ ] `backend.dockerfile` - バックエンド用
  - Python 3.11 ベース ✓
  - 依存関係インストール ✓
  - ホットリロード対応 ✓

- [ ] `frontend.dockerfile` - フロントエンド用
  - Node.js 18 ベース ✓
  - npm install ✓

- [ ] `.env.example` - 環境変数テンプレート
  - DATABASE_URL ✓
  - REACT_APP_API_URL ✓

- [ ] `.env` - 実環境変数ファイル
  - `.env.example`から コピー ✓

### ドキュメント（6ファイル）

- [ ] `README.md` - プロジェクト全体説明書
  - プロジェクト目的 ✓
  - システム構成図 ✓
  - クイックスタート ✓
  - 6分類説明 ✓

- [ ] `docs/QUICKSTART.md` - 5分クイックスタート
  - 5分で開始 ✓
  - よく使うAPI ✓
  - トラブル対応 ✓

- [ ] `docs/implementation_guide.md` - 詳細実装ガイド
  - セットアップ手順（Docker/ローカル） ✓
  - API リファレンス ✓
  - カスタマイズガイド ✓
  - トラブルシューティング ✓

- [ ] `docs/data_schema.md` - データスキーマ
  - テーブル仕様（4つ） ✓
  - CSVフォーマット ✓
  - サンプルデータ ✓

- [ ] `docs/PROJECT_STRUCTURE.md` - プロジェクト構造
  - ディレクトリ構図 ✓
  - コード統計 ✓
  - ビジネスロジック説明 ✓

- [ ] `CONSTRUCTION_GUIDE.md` - 構築手順書
  - ステップバイステップ ✓
  - プロンプトテンプレート ✓
  - トラブルシューティング ✓

### セットアップスクリプト（2ファイル）

- [ ] `setup.sh` - Linux/macOS 用
  - ディレクトリ作成 ✓
  - 環境変数設定 ✓
  - Docker ビルド・起動 ✓
  - 動作確認 ✓

- [ ] `setup.ps1` - Windows 用 (PowerShell)
  - 同様の機能 ✓

- [ ] `.gitignore` - Git 除外設定

---

## 🐳 Docker セットアップ

### イメージビルド

- [ ] イメージが正常にビルドされる
  ```bash
  docker-compose build
  # Successfully built ... のメッセージを確認
  ```

- [ ] ビルドサイズが合理的（2-3GB程度）
  ```bash
  docker images | grep business-analysis
  ```

### コンテナ起動

- [ ] 全コンテナが "Up" 状態
  ```bash
  docker-compose up -d
  docker-compose ps
  # STATUS が "Up" であることを確認
  ```

- [ ] ポート設定が正しい
  - [ ] フロント: 3000
  - [ ] バック: 8000
  - [ ] DB: 5432

### DB 起動確認

- [ ] PostgreSQL が起動（30秒以内）
  ```bash
  docker-compose logs postgres | grep "ready to accept"
  ```

- [ ] テーブルが初期化
  ```bash
  docker-compose exec postgres psql -U business_user -d business_analysis -c "\dt"
  ```

- [ ] テーブル数 = 4
  - [ ] companies
  - [ ] business_plans
  - [ ] challenges
  - [ ] company_challenges

---

## 🚀 API 動作確認

### ヘルスチェック

- [ ] API が起動（2分以内）
  ```bash
  curl http://localhost:8000/api/health
  # {"status":"ok"} を返す
  ```

### Swagger UI

- [ ] http://localhost:8000/docs にアクセス可能
  - [ ] 10個のエンドポイントが表示される
  - [ ] Try it out で動作確認可能

### エンドポイント確認

- [ ] POST /api/companies/bulk-upload
  - [ ] CSVファイルを受け付ける
  - [ ] status: "success" を返す

- [ ] GET /api/companies
  - [ ] 企業データを返す
  - [ ] フィルタ機能が動作

- [ ] GET /api/analysis/regional
  - [ ] 8地域のデータを返す

- [ ] GET /api/analysis/industry
  - [ ] 産業別データを返す

- [ ] GET /api/analysis/classification
  - [ ] 6分類のデータを返す

- [ ] GET /api/dashboard/summary
  - [ ] ダッシュボード概要を返す
  - [ ] 全体統計を含む

- [ ] GET /api/challenges/ranking
  - [ ] 20個の課題をランキング
  - [ ] overall_impact_score で降順ソート

- [ ] GET /api/challenges/ai-solvable
  - [ ] AI解決可能な課題をサマリー
  - [ ] 解決率を計算

- [ ] GET /api/challenges/implementation-roadmap
  - [ ] ロードマップを生成
  - [ ] Q1-Q4 のフェーズに分類

---

## 💻 フロントエンド確認

### アクセス確認

- [ ] http://localhost:3000 にアクセス可能
  - [ ] ダッシュボードが表示される
  - [ ] コンソールにエラーがない

### UI 要素の確認

- [ ] タブナビゲーション
  - [ ] 概要、分類、地域、産業、課題の5タブ
  - [ ] タブ切り替えが動作

- [ ] OverviewSection
  - [ ] メトリクスカード4つ表示
  - [ ] 企業数、補助金、平均補助金、成功確度

- [ ] ClassificationSection
  - [ ] 6分類のプログレスバー
  - [ ] 企業数と割合表示

- [ ] RegionalSection
  - [ ] 8地域のカード表示
  - [ ] 統計情報を含む

- [ ] IndustrySection
  - [ ] テーブル表示（TOP 10）
  - [ ] ソート機能（実装時）

- [ ] ChallengesSection
  - [ ] テーブル表示（TOP 15）
  - [ ] 視点別の色分け（人=青、もの=緑、金=橙）
  - [ ] 優先度表示

### レスポンシブ確認

- [ ] デスクトップ表示 (1920x1080)
  - [ ] レイアウトが正しい

- [ ] タブレット表示 (768x1024)
  - [ ] グリッドが1列に変更

- [ ] モバイル表示 (375x667)
  - [ ] テーブルが見やすい（スクロール対応）

---

## 📊 データインポート確認

### サンプルデータ

- [ ] sample_data.csv が作成される
- [ ] 3行のサンプルデータを含む

```bash
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@sample_data.csv"
# status: "success" を返す
```

- [ ] データベースに保存される
  ```bash
  curl http://localhost:8000/api/companies | jq '.[] | .company_name'
  # "テック企業A", "グリーン企業B", "DX企業C" が表示
  ```

### 分類機能確認

- [ ] 自動分類が動作
  ```bash
  curl http://localhost:8000/api/analysis/classification | jq
  # 6分類のデータが返される
  ```

- [ ] スコアが計算される
  ```bash
  curl http://localhost:8000/api/companies | jq '.[] | .business_plans[0].success_probability'
  # 0-100 の数値が返される
  ```

### 分析結果確認

- [ ] 地域別分析が動作
  - [ ] 関東、関西のデータが含まれる

- [ ] 産業別分析が動作
  - [ ] 製造業、リサイクル、情報通信が含まれる

- [ ] ダッシュボード更新
  - [ ] http://localhost:3000 の数字が更新される

---

## 🔍 分類・分析ロジック確認

### 6分類機能

- [ ] テキスト分析でキーワード抽出
- [ ] 6分類に自動分類（100%成功率）
  - [ ] プラットフォーム型: 0社
  - [ ] リユース・循環型: 1社 (グリーン企業B)
  - [ ] 自動化・省人化: 1社 (テック企業A)
  - [ ] DX・デジタル化: 1社 (DX企業C)
  - [ ] 多角化・事業拡大: 0社
  - [ ] ニッチ化・高付加価値化: 0社

- [ ] スコアが合理的（プラス）
  - [ ] 各分類のスコアが 0-100

### 分析エンジン

- [ ] 地域別集計
  - [ ] 関東: 2企業
  - [ ] 関西: 1企業

- [ ] 産業別集計
  - [ ] 製造業: 1企業
  - [ ] リサイクル業: 1企業
  - [ ] 情報通信: 1企業

- [ ] 補助金統計
  - [ ] 総額: 150,000,000 円
  - [ ] 平均: 50,000,000 円

### 課題ランキング

- [ ] 20個の課題すべてが定義
  - [ ] 人: 7項目
  - [ ] もの: 7項目
  - [ ] 金: 6項目

- [ ] AI解決可能性が判定
  - [ ] 14項目がAI解決可能
  - [ ] 6項目がAI解決不可

- [ ] 優先度が付与
  - [ ] High, Medium, Low に分類

---

## 🛠️ カスタマイズ・拡張確認

### 分類ルール変更

- [ ] `classification_service.py`の`KEYWORDS`を編集可能
  ```python
  KEYWORDS = {
      "platform": ["キーワード1", "キーワード2", ...],
      ...
  }
  ```

- [ ] 分類結果が即座に反映（再起動なし）

### 課題追加

- [ ] `challenge_ranking_service.py`の`CHALLENGE_DETAILS`を編集可能
  ```python
  CHALLENGE_DETAILS = {
      "新規課題": {
          "year": 2026,
          "quarter": 1,
          ...
      }
  }
  ```

### ダッシュボード拡張

- [ ] `Dashboard.tsx`に新しいセクションを追加可能
- [ ] CSS スタイルを追加・変更可能

---

## 🔒 セキュリティ確認

### 本番対応前の確認

- [ ] `.env` ファイルが `.gitignore` に含まれている
- [ ] `requirements.txt` で依存バージョンが固定
- [ ] API が CORS を適切に設定
- [ ] データベースパスワードがランダム（本番環境では変更）

---

## 📝 ドキュメント確認

- [ ] README.md が完全
- [ ] QUICKSTART.md が5分で実行可能
- [ ] implementation_guide.md が詳細
- [ ] data_schema.md が正確
- [ ] PROJECT_STRUCTURE.md が最新

---

## ✨ 最終確認

### 総合テスト

- [ ] ゼロから docker-compose up で全機能が動作
- [ ] サンプルデータで分析結果が表示される
- [ ] エラーログがない

### パフォーマンス

- [ ] API レスポンス時間 < 1秒
- [ ] フロントエンド ページ遷移 < 500ms
- [ ] メモリ使用量 < 2GB

### 運用確認

- [ ] 正常な停止: `docker-compose down` が成功
- [ ] 正常な再起動: `docker-compose restart` で復帰
- [ ] ログが見やすい: `docker-compose logs` で確認可能

---

## 🎯 完了基準

すべてのチェックボックスに ✅ が付いた時点で、プロジェクトは **本番運用可能状態** です。

**最後に確認すべき項目:**

```bash
# 1. すべてのコンテナが Up
docker-compose ps

# 2. API が応答
curl http://localhost:8000/api/health

# 3. フロントエンドが表示
curl -s http://localhost:3000 | head -20

# 4. ログがクリーン
docker-compose logs | grep -i error
# エラーが表示されないこと
```

---

**このチェックリストをすべてクリアしたら、プロジェクトは完成です！**

