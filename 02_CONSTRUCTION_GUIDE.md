# 事業戦略分析プラットフォーム構築ガイド

## 📋 目次

1. [前提条件](#前提条件)
2. [ステップバイステップ手順](#ステップバイステップ手順)
3. [使用するプロンプト](#使用するプロンプト)
4. [検証チェックリスト](#検証チェックリスト)
5. [トラブルシューティング](#トラブルシューティング)

---

## 前提条件

### 環境要件

- **OS**: Windows 10+, macOS 10.15+, Linux (Ubuntu 20.04+)
- **Docker**: 20.10以上
- **Docker Compose**: 2.0以上
- **Git**: 2.30以上
- **ディスク容量**: 5GB以上
- **メモリ**: 4GB以上（推奨8GB）

### 事前準備

```bash
# Dockerがインストール済みか確認
docker --version
docker-compose --version

# 出力例:
# Docker version 20.10.12
# Docker Compose version 2.0.1
```

---

## ステップバイステップ手順

### ステップ1: リポジトリ作成（5分）

#### 1-1. ローカルにプロジェクトディレクトリを作成

```bash
# プロジェクトディレクトリを作成
mkdir business-analysis
cd business-analysis

# Gitリポジトリを初期化
git init
git config user.email "your-email@example.com"
git config user.name "Your Name"
```

#### 1-2. ディレクトリ構造を作成

```bash
# フォルダ構造を作成
mkdir -p backend/app/{models,schemas,services,database}
mkdir -p frontend/src/{components,services,types,public}
mkdir -p docs

# 初期化ファイルを作成
touch backend/app/__init__.py
touch frontend/src/index.tsx
touch frontend/public/index.html
```

### ステップ2: バックエンドファイルを作成（10分）

以下の**プロンプト1**を使用して、各ファイルを生成します。

#### 2-1. requirements.txt の作成

**実行コマンド:**
```bash
cat > requirements.txt << 'EOF'
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
pydantic==2.5.0
pydantic-settings==2.1.0
python-dotenv==1.0.0
pandas==2.1.3
numpy==1.26.2
scikit-learn==1.3.2
alembic==1.12.1
httpx==0.25.2
pytest==7.4.3
pytest-asyncio==0.21.1
python-multipart==0.0.6
cors==1.0.1
EOF
```

#### 2-2. バックエンドモデルを作成

**実行コマンド:**
```bash
# models/business.py を作成（前のセッションで提供したコードをコピペ）
# 約200行のSQLAlchemyモデル
```

**生成手順:**
- `backend/app/models/business.py`にコードをコピペ
- 4つのテーブル定義（Company, BusinessPlan, Challenge, CompanyChallenge）が含まれることを確認

#### 2-3. Pydanticスキーマを作成

**実行コマンド:**
```bash
# schemas/business_schema.py を作成（約250行）
```

**確認項目:**
- CompanyCreate, CompanyResponse
- BusinessPlanCreate, BusinessPlanResponse
- ChallengeRankingItem
- DashboardSummary

#### 2-4. サービス層を作成

**3つのサービスファイルを作成:**

1. `backend/app/services/classification_service.py` (200行)
   - 6分類エンジン実装
   - キーワード辞書

2. `backend/app/services/analysis_service.py` (250行)
   - 地域別・産業別・分類別分析
   - 勝利パターン抽出

3. `backend/app/services/challenge_ranking_service.py` (350行)
   - 20視点課題定義
   - インパクト度スコアリング
   - AI解決可能性判定

#### 2-5. データベース接続管理

**実行コマンド:**
```bash
# database/db.py を作成（100行）
```

**確認項目:**
- PostgreSQL接続文字列
- SessionLocal ファクトリ
- create_tables(), drop_tables()関数

#### 2-6. FastAPI メインアプリケーション

**実行コマンド:**
```bash
# app/main.py を作成（300行）
```

**確認項目:**
- FastAPI()インスタンス作成
- CORSミドルウェア設定
- 10個のエンドポイント実装
  - POST /api/companies/bulk-upload
  - GET /api/companies
  - GET /api/analysis/regional
  - GET /api/analysis/industry
  - GET /api/analysis/classification
  - GET /api/dashboard/summary
  - GET /api/challenges/ranking
  - GET /api/challenges/ai-solvable
  - GET /api/challenges/implementation-roadmap
  - GET /api/health

### ステップ3: フロントエンドファイルを作成（10分）

#### 3-1. package.json を作成

```bash
cat > frontend/package.json << 'EOF'
{
  "name": "business-analysis-frontend",
  "version": "1.0.0",
  "description": "事業戦略分析ダッシュボード",
  "private": true,
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "5.0.1",
    "axios": "^1.6.0",
    "typescript": "^4.9.5"
  },
  "devDependencies": {
    "@types/react": "^18.0.33",
    "@types/react-dom": "^18.0.11",
    "@types/node": "^18.15.10"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  },
  "eslintConfig": {
    "extends": ["react-app"]
  },
  "browserslist": {
    "production": [">0.2%", "not dead", "not op_mini all"],
    "development": ["last 1 chrome version", "last 1 firefox version", "last 1 safari version"]
  }
}
EOF
```

#### 3-2. React ダッシュボードコンポーネント

**実行コマンド:**
```bash
# src/components/Dashboard.tsx を作成（400行）
# src/components/Dashboard.css を作成（350行）
```

**確認項目:**
- 5つのビューセクション実装
- TypeScript型安全性
- Axiosでバックエンドと連携
- レスポンシブデザイン

#### 3-3. TypeScript設定

```bash
cat > frontend/tsconfig.json << 'EOF'
{
  "compilerOptions": {
    "target": "ES2020",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "jsx": "react-jsx",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src"],
  "exclude": ["node_modules"]
}
EOF
```

#### 3-4. HTML エントリーポイント

```bash
cat > frontend/public/index.html << 'EOF'
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>事業戦略分析ダッシュボード</title>
</head>
<body>
  <div id="root"></div>
</body>
</html>
EOF
```

### ステップ4: インフラストラクチャ設定（5分）

#### 4-1. Docker Compose設定

```bash
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: business_user
      POSTGRES_PASSWORD: business_password
      POSTGRES_DB: business_analysis
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U business_user"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: .
      dockerfile: backend.dockerfile
    environment:
      DATABASE_URL: postgresql://business_user:business_password@postgres:5432/business_analysis
      ENVIRONMENT: development
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app/backend
    depends_on:
      postgres:
        condition: service_healthy
    command: python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload

  frontend:
    build:
      context: .
      dockerfile: frontend.dockerfile
    environment:
      REACT_APP_API_URL: http://localhost:8000/api
    ports:
      - "3000:3000"
    volumes:
      - ./frontend/src:/app/src
    depends_on:
      - backend

volumes:
  postgres_data:
EOF
```

#### 4-2. Dockerfile (Backend)

```bash
cat > backend.dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y gcc postgresql-client && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
EOF
```

#### 4-3. Dockerfile (Frontend)

```bash
cat > frontend.dockerfile << 'EOF'
FROM node:18-alpine

WORKDIR /app

COPY frontend/package*.json ./

RUN npm install

COPY frontend/src ./src
COPY frontend/public ./public
COPY frontend/tsconfig.json ./

EXPOSE 3000

CMD ["npm", "start"]
EOF
```

#### 4-4. 環境変数ファイル

```bash
cat > .env.example << 'EOF'
DATABASE_URL=postgresql://user:password@localhost:5432/business_analysis
API_HOST=0.0.0.0
API_PORT=8000
ENVIRONMENT=development
REACT_APP_API_URL=http://localhost:8000/api
EOF

cp .env.example .env
```

### ステップ5: ドキュメント作成（5分）

以下の4つのドキュメントを作成（前のセッションで提供したコードをコピペ）：

```bash
# 1. docs/QUICKSTART.md - 5分クイックスタート
# 2. docs/implementation_guide.md - 詳細実装ガイド
# 3. docs/data_schema.md - データスキーマ定義
# 4. docs/PROJECT_STRUCTURE.md - プロジェクト構造図

# メインのREADME.mdも作成
# README.md - プロジェクト全体説明書
```

### ステップ6: Git設定（3分）

```bash
# .gitignoreを作成
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/
dist/
build/

# Node
node_modules/
npm-debug.log
yarn-error.log
build/
dist/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# Environment
.env
.env.local

# Docker
.dockerignore

# DB
postgres_data/
EOF

# Gitに追加
git add .
git commit -m "Initial commit: Complete business analysis platform"
```

### ステップ7: ローカル環境で起動確認（5分）

#### 7-1. Dockerで起動

```bash
# イメージをビルドして起動
docker-compose up -d

# 起動待機（30秒～2分）
sleep 30

# ステータス確認
docker-compose ps

# 出力例:
# NAME                 COMMAND                  SERVICE      STATUS
# postgres             "docker-entrypoint..."   postgres     Up 15s (healthy)
# backend              "python -m uvicorn..."   backend      Up 10s
# frontend             "docker-entrypoint..."   frontend     Up 10s
```

#### 7-2. ブラウザで確認

```bash
# フロントエンド（自動で http://localhost:3000 が開く）
open http://localhost:3000
# または
# Windows: start http://localhost:3000
# Linux: xdg-open http://localhost:3000

# API仕様書（Swagger UI）
open http://localhost:8000/docs
```

#### 7-3. APIの動作確認

```bash
# ヘルスチェック
curl http://localhost:8000/api/health
# 出力: {"status":"ok"}

# ダッシュボード概要（データなしで初期値が返される）
curl http://localhost:8000/api/dashboard/summary | jq
```

### ステップ8: サンプルデータをインポート（3分）

```bash
# サンプルCSVファイルを作成
cat > sample_data.csv << 'EOF'
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
テック企業A,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器,AI品質検査自動化,画像認識AIによる検査自動化で人員を20%削減,50000000,80000000,13,"品質向上,省人化,効率化"
グリーン企業B,鈴木花子,2005,100,1億円,関西,大阪府,リサイクル業,廃棄物処理,食品リサイクルプラットフォーム,飲食店の余剰食材をマッチング,40000000,60000000,13,"廃棄削減,環境対応"
DX企業C,佐藤次郎,2015,30,3000万円,関東,神奈川県,情報通信,ソフトウェア,クラウドERP開発,低コストクラウドERPシステム,60000000,100000000,12,"DX推進,市場開拓"
EOF

# CSVをアップロード
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@sample_data.csv"

# 出力例:
# {
#   "status": "success",
#   "companies_created": 3,
#   "plans_created": 3,
#   "errors": []
# }
```

#### 確認

```bash
# 企業一覧を取得
curl http://localhost:8000/api/companies | jq

# ダッシュボード概要を確認（データが反映されている）
curl http://localhost:8000/api/dashboard/summary | jq

# 分類別分析
curl http://localhost:8000/api/analysis/classification | jq

# 課題ランキング（TOP 3）
curl http://localhost:8000/api/challenges/ranking | jq '.[0:3]'
```

### ステップ9: 実際のデータをインポート（10分）

#### 9-1. CSVファイルを準備

`docs/data_schema.md`に従って、以下の形式のCSVを作成：

```csv
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
```

#### 9-2. データをアップロード

```bash
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@your_actual_data.csv"
```

#### 9-3. 結果を確認

```bash
# ダッシュボードで結果を確認
# http://localhost:3000 をブラウザで開く

# または API で確認
curl http://localhost:8000/api/analysis/regional | jq
curl http://localhost:8000/api/analysis/industry | jq '.[:5]'  # TOP 5
curl http://localhost:8000/api/challenges/ranking | jq '.[:10]' # TOP 10
```

---

## 使用するプロンプト

このセクションでは、各ステップで AI（Claude等）に指示する際のプロンプトテンプレートを提供します。

### プロンプト1: バックエンド全体の生成（単一で使用可能）

```
# 指示：事業再構築補助金分析プラットフォームのバックエンド実装

以下の要件に従って、FastAPIベースのPythonバックエンドを実装してください。

## 要件

### 1. データモデル（SQLAlchemy）
- Company テーブル: 企業情報（company_name, region, prefecture, industry_major, industry_minor等）
- BusinessPlan テーブル: 事業計画情報（plan_title, plan_description, classification_type, success_probability等）
- Challenge テーブル: 2026/2027年問題マスタ（challenge_name, perspective（人/もの/金）, ai_solvable等）
- CompanyChallenge テーブル: 企業と課題の関連（impact_severity, response_difficulty等）

### 2. 6分類エンジン
- 以下の6分類に事業計画を自動分類：
  1. プラットフォーム型
  2. リユース・循環型
  3. 自動化・省人化
  4. DX・デジタル化
  5. 多角化・事業拡大
  6. ニッチ化・高付加価値化
- キーワードマッチングベースのスコアリング
- 各分類のスコア（0-100）を計算

### 3. 分析エンジン
- 地域別分析（8地域）
- 産業別分析（18業種）
- 分類別統計
- 勝利パターン抽出（成功確度70%以上）

### 4. 課題ランキングエンジン
- 20視点の課題定義（人7項目、もの7項目、金6項目）
- インパクト度スコア = (企業数×0.3) + (平均影響度×10) + (対応難度×8)
- AI解決可能性判定（14項目がAI解決可能）
- 実装ロードマップ生成

### 5. FastAPI エンドポイント
以下のエンドポイントを実装：
- POST /api/companies/bulk-upload - CSV一括アップロード
- GET /api/companies - 企業一覧取得
- GET /api/analysis/regional - 地域別分析
- GET /api/analysis/industry - 産業別分析
- GET /api/analysis/classification - 分類別統計
- GET /api/dashboard/summary - ダッシュボード概要
- GET /api/challenges/ranking - 課題ランキング
- GET /api/challenges/ai-solvable - AI解決可能な課題
- GET /api/challenges/implementation-roadmap - AI導入ロードマップ
- GET /api/health - ヘルスチェック

## 実装フレームワーク
- FastAPI（非同期API）
- SQLAlchemy（ORM）
- Pydantic（バリデーション）
- PostgreSQL（データベース）

## 出力内容
1. requirements.txt - 依存パッケージ一覧
2. backend/app/models/business.py - SQLAlchemyモデル定義
3. backend/app/schemas/business_schema.py - Pydanticスキーマ
4. backend/app/services/classification_service.py - 6分類エンジン
5. backend/app/services/analysis_service.py - 分析エンジン
6. backend/app/services/challenge_ranking_service.py - 課題ランキング
7. backend/app/database/db.py - DB接続管理
8. backend/app/main.py - FastAPI メインアプリケーション

完全に動作するコードを提供してください。
```

### プロンプト2: フロントエンド全体の生成

```
# 指示：事業戦略分析ダッシュボードのReactフロントエンド実装

## 要件

### 1. コンポーネント構成
以下の5つのビューセクションを含むダッシュボードを実装：

1. **OverviewSection**
   - 企業数、補助金総額、平均補助金、平均成功確度をメトリクスカードで表示
   - 2026/2027年問題の概況（課題数、AI解決可能数、解決率）を表示

2. **ClassificationSection**
   - 6分類の構成比をプログレスバーで表示
   - 企業数と割合を表示

3. **RegionalSection**
   - 8地域別の企業数、補助金総額、成功率をカード表示

4. **IndustrySection**
   - 産業別ランキング（TOP 10）をテーブル表示
   - 企業数、補助金総額、1社平均、成功確度を表示

5. **ChallengesSection**
   - 課題ランキング（TOP 15）をテーブル表示
   - ランク、課題名、視点（人/もの/金）、影響企業数、インパクト度、AI解決可否、優先度を表示

### 2. ビジュアル設計
- レスポンシブデザイン（モバイル対応）
- グラデーション背景
- カードベースのレイアウト
- テーブルのホバー効果
- 色分け（視点別：人は青、ものは緑、金はオレンジ）

### 3. 機能
- タブナビゲーション（概要、分類、地域、産業、課題）
- Axiosで バックエンド API と連携
- ローディング状態の表示
- 数字のフォーマット（日本語3桁区切り）

### 4. 技術スタック
- React 18
- TypeScript
- Axios
- CSS3（Grid/Flex）

## 出力内容
1. frontend/package.json - npm設定
2. frontend/tsconfig.json - TypeScript設定
3. frontend/src/components/Dashboard.tsx - Reactコンポーネント（400行）
4. frontend/src/components/Dashboard.css - スタイリング（350行）

完全に動作するコードを提供してください。インターフェースはモダンで、専門的な見た目にしてください。
```

### プロンプト3: ドキュメント生成

```
# 指示：プロジェクト実装ガイド・ドキュメント作成

## 作成するドキュメント

1. **QUICKSTART.md** - 5分で開始するガイド
   - 環境準備（1分）
   - Docker起動（2分）
   - ブラウザ確認（2分）
   - サンプルデータインポート
   - よく使うAPI
   - トラブル対応（ポート競合、DB接続、フロント表示）

2. **implementation_guide.md** - 詳細実装ガイド（40ページ相当）
   - セットアップ手順（Docker/ローカル両方）
   - データのインポート方法
   - 6分類システムの詳細説明（6種類×成功要因・リスク・AI活用）
   - 2026/2027年問題の20視点定義と詳細
   - APIリファレンス（全エンドポイント）
   - カスタマイズガイド（分類ルール変更、課題追加）
   - トラブルシューティング
   - パフォーマンス最適化

3. **data_schema.md** - データスキーマ定義
   - 4つのテーブル仕様（Companies, BusinessPlans, Challenges, CompanyChallenges）
   - CSVインポートフォーマット（カラム説明・例）
   - 地域定義（8地域）
   - 産業大分類（18業種）
   - 自動分類ロジック
   - サンプルデータ

4. **PROJECT_STRUCTURE.md** - プロジェクト構造図
   - ディレクトリツリー
   - ファイル数統計
   - コード行数統計
   - 主要なビジネスロジック説明
   - データフロー図
   - 開発環境構築時間
   - セキュリティ・本番対応の推奨事項

5. **README.md** - プロジェクト全体説明書
   - プロジェクト目的
   - 主要機能
   - システム構成図
   - クイックスタート
   - API一覧
   - 6分類システムの詳細
   - 2026/2027年問題（20視点）
   - 技術スタック
   - カスタマイズ方法
   - トラブルシューティング

すべてのドキュメントはマークダウン形式で、具体的な例とコマンドを含めてください。
```

### プロンプト4: インフラ設定生成

```
# 指示：Docker環境構築スクリプト作成

## 要件

以下の3つのDocker関連ファイルを作成：

1. **docker-compose.yml**
   - PostgreSQL 15（Alpine）
   - FastAPI バックエンド
   - React フロントエンド
   - ネットワーク設定
   - ボリューム設定（postgres_data永続化）
   - ヘルスチェック設定

2. **backend.dockerfile**
   - Python 3.11 ベース
   - 必要なシステムパッケージをインストール
   - requirements.txtから依存関係をインストール
   - ホットリロード対応（--reload フラグ）

3. **frontend.dockerfile**
   - Node.js 18 ベース
   - npm install実行
   - React開発サーバーで実行

## ポート設定
- フロントエンド: 3000
- バックエンド: 8000
- PostgreSQL: 5432

## 環境変数
- DATABASE_URL: PostgreSQL接続文字列
- API_HOST/API_PORT: バックエンド設定
- REACT_APP_API_URL: フロントエンドから見たAPI URL
- ENVIRONMENT: development/production

完全に動作するファイルを提供してください。
```

---

## 検証チェックリスト

実装完了後、以下の項目を確認してください。

### ✅ ファイルの確認

```bash
# バックエンド
[ ] backend/app/main.py
[ ] backend/app/models/business.py
[ ] backend/app/schemas/business_schema.py
[ ] backend/app/services/classification_service.py
[ ] backend/app/services/analysis_service.py
[ ] backend/app/services/challenge_ranking_service.py
[ ] backend/app/database/db.py
[ ] requirements.txt
[ ] backend.dockerfile

# フロントエンド
[ ] frontend/src/components/Dashboard.tsx
[ ] frontend/src/components/Dashboard.css
[ ] frontend/package.json
[ ] frontend/tsconfig.json
[ ] frontend.dockerfile

# インフラ
[ ] docker-compose.yml
[ ] .env.example

# ドキュメント
[ ] README.md
[ ] docs/QUICKSTART.md
[ ] docs/implementation_guide.md
[ ] docs/data_schema.md
[ ] docs/PROJECT_STRUCTURE.md
```

### ✅ Docker起動テスト

```bash
# イメージビルド
[ ] docker-compose build が成功

# コンテナ起動
[ ] docker-compose up -d が成功
[ ] docker-compose ps で全コンテナが Up 状態

# DB接続
[ ] docker-compose logs postgres に エラーがない
[ ] テーブルが自動作成される

# バックエンド
[ ] http://localhost:8000/api/health が {"status":"ok"}を返す
[ ] http://localhost:8000/docs が Swagger UI を表示
[ ] バックエンドログにエラーがない

# フロントエンド
[ ] http://localhost:3000 が ダッシュボード を表示
[ ] タブナビゲーションが動作
[ ] フロントエンドログにエラーがない
```

### ✅ API テスト

```bash
# 企業データアップロード
[ ] POST /api/companies/bulk-upload がCSVを受け付ける
[ ] アップロード後に企業が DB に保存される

# 分析API
[ ] GET /api/analysis/regional が地域別データを返す
[ ] GET /api/analysis/industry が産業別データを返す
[ ] GET /api/analysis/classification が分類別データを返す

# ダッシュボード
[ ] GET /api/dashboard/summary がサマリーを返す
[ ] ダッシュボード UI がデータを表示

# 課題ランキング
[ ] GET /api/challenges/ranking が課題をランキング化
[ ] GET /api/challenges/ai-solvable がAI解決課題をサマリー
[ ] GET /api/challenges/implementation-roadmap がロードマップを返す
```

### ✅ 機能テスト

```bash
# 分類機能
[ ] テキスト分析で事業計画が 6分類 に自動分類される
[ ] スコア（0-100）が算出される
[ ] 成功確度が決定される

# 分析機能
[ ] 地域別統計が正しく計算される
[ ] 産業別統計が正しく計算される
[ ] 勝利パターンが成功確度70%で抽出される

# 課題ランキング
[ ] 20個の課題すべてが定義されている
[ ] インパクト度スコアが計算される
[ ] AI解決可能性が判定される
[ ] 優先度（High/Medium/Low）が付与される

# UI/UX
[ ] ダッシュボードがレスポンシブ（モバイル対応）
[ ] テーブルの並べ替えが機能（実装時）
[ ] グラフがレンダリングされる（実装時）
```

---

## トラブルシューティング

### ❌ Dockerが起動しない

```bash
# ステップ1: ポート確認
lsof -i :3000
lsof -i :8000
lsof -i :5432

# 既存プロセスを停止
kill -9 <PID>

# ステップ2: イメージをリセット
docker-compose down
docker system prune -a

# ステップ3: 再ビルド
docker-compose build --no-cache
docker-compose up -d

# ステップ4: ログ確認
docker-compose logs -f backend
```

### ❌ PostgreSQL に接続できない

```bash
# ステップ1: DB コンテナのログ確認
docker-compose logs postgres

# ステップ2: DB が初期化されたか確認
docker-compose exec postgres psql -U business_user -d business_analysis -c "\dt"

# ステップ3: 接続文字列確認
# .env ファイルで DATABASE_URL を確認

# ステップ4: DB 再初期化
docker-compose down
docker volume rm business-analysis_postgres_data
docker-compose up -d
```

### ❌ API が起動しない

```bash
# ステップ1: バックエンドログを確認
docker-compose logs backend

# ステップ2: 依存関係を確認
docker-compose exec backend pip list

# ステップ3: ポート競合を確認
lsof -i :8000

# ステップ4: requirements.txt を確認
cat requirements.txt

# ステップ5: 再ビルド
docker-compose down
docker-compose build --no-cache backend
docker-compose up -d
```

### ❌ フロントが表示されない

```bash
# ステップ1: フロントエンドログを確認
docker-compose logs frontend

# ステップ2: ブラウザキャッシュをクリア
# Ctrl+Shift+Delete（Chrome/Firefox）
# Cmd+Shift+Delete（Safari）

# ステップ3: npm install を再実行
docker-compose exec frontend npm install

# ステップ4: コンテナを再起動
docker-compose restart frontend

# ステップ5: 環境変数を確認
docker-compose exec frontend env | grep REACT_APP
```

### ❌ CSV アップロードが失敗する

```bash
# ステップ1: CSV フォーマットを確認
# docs/data_schema.md に従っているか確認

# ステップ2: エンコーディングを確認（UTF-8 であること）
file sample_data.csv

# ステップ3: APIレスポンスを確認
curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
  -F "file=@sample_data.csv" | jq

# ステップ4: バックエンドログを確認
docker-compose logs backend | grep -i error
```

### ❌ データが表示されない

```bash
# ステップ1: DB にデータが存在するか確認
docker-compose exec postgres psql -U business_user -d business_analysis \
  -c "SELECT COUNT(*) FROM companies;"

# ステップ2: API がデータを返すか確認
curl http://localhost:8000/api/dashboard/summary | jq

# ステップ3: ダッシュボードをリロード
# Ctrl+Shift+R（ハードリロード）

# ステップ4: 開発者ツールを確認
# F12 で開く → Console/Network タブでエラーを確認
```

---

## 次のステップ

プロジェクトの構築が完了したら：

1. **実際のデータを準備**
   - `docs/data_schema.md`に従ってCSVを作成

2. **ダッシュボードで分析**
   - 6分類の分布を確認
   - 勝てるパターンを特定

3. **課題ランキングを確認**
   - インパクト度が高い課題を把握
   - AI導入ロードマップを立案

4. **カスタマイズ**
   - 分類ルールを調整
   - 新しい課題を追加
   - ダッシュボードを拡張

---

**完全に動作するシステムの構築まで、この手順に従ってください。**

