#!/bin/bash

# 事業戦略分析プラットフォーム 自動セットアップスクリプト
# 使用方法: bash setup.sh

set -e

# 色定義
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ヘルパー関数
print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Step 0: 前提条件確認
print_header "Step 0: 前提条件確認"

# Docker確認
if ! command -v docker &> /dev/null; then
    print_error "Docker がインストールされていません"
    exit 1
fi
print_success "Docker がインストール済み ($(docker --version))"

# Docker Compose確認
if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose がインストールされていません"
    exit 1
fi
print_success "Docker Compose がインストール済み ($(docker-compose --version))"

# Git確認
if ! command -v git &> /dev/null; then
    print_warning "Git がインストールされていません（オプション）"
else
    print_success "Git がインストール済み ($(git --version))"
fi

# Step 1: プロジェクトディレクトリ構造を作成
print_header "Step 1: プロジェクトディレクトリ構造を作成"

mkdir -p backend/app/{models,schemas,services,database}
print_success "backend ディレクトリ構造を作成"

mkdir -p frontend/src/{components,services,types,public}
print_success "frontend ディレクトリ構造を作成"

mkdir -p docs
print_success "docs ディレクトリを作成"

# 初期化ファイル
touch backend/app/__init__.py
print_success "初期化ファイルを作成"

# Step 2: 環境変数ファイルを設定
print_header "Step 2: 環境変数ファイルを設定"

if [ ! -f .env ]; then
    cat > .env << 'EOF'
DATABASE_URL=postgresql://business_user:business_password@postgres:5432/business_analysis
SQLALCHEMY_TRACK_MODIFICATIONS=False
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true
REACT_APP_API_URL=http://localhost:8000/api
ENVIRONMENT=development
EOF
    print_success ".env ファイルを作成"
else
    print_warning ".env ファイルは既に存在します（スキップ）"
fi

# Step 3: Docker イメージをビルド
print_header "Step 3: Docker イメージをビルド"

print_warning "Docker イメージをビルド中（5～10分かかります）..."
docker-compose build

if [ $? -eq 0 ]; then
    print_success "Docker イメージのビルドが完了"
else
    print_error "Docker イメージのビルドに失敗"
    exit 1
fi

# Step 4: コンテナを起動
print_header "Step 4: コンテナを起動"

docker-compose up -d

if [ $? -eq 0 ]; then
    print_success "コンテナが起動しました"
else
    print_error "コンテナの起動に失敗"
    exit 1
fi

# Step 5: DB が起動するまで待機
print_header "Step 5: データベースが起動するまで待機"

for i in {1..30}; do
    if docker-compose exec postgres pg_isready -U business_user > /dev/null 2>&1; then
        print_success "PostgreSQL が起動しました"
        break
    fi
    if [ $i -eq 30 ]; then
        print_error "PostgreSQL の起動がタイムアウト"
        exit 1
    fi
    echo "待機中... ($i/30)"
    sleep 1
done

# Step 6: テーブルが初期化されたか確認
print_header "Step 6: データベーステーブルを確認"

sleep 3  # API起動を待つ

# API が起動するまで待機
for i in {1..30}; do
    if curl -s http://localhost:8000/api/health > /dev/null 2>&1; then
        print_success "バックエンド API が起動しました"
        break
    fi
    if [ $i -eq 30 ]; then
        print_error "バックエンド API の起動がタイムアウト"
        docker-compose logs backend
        exit 1
    fi
    echo "API起動待機中... ($i/30)"
    sleep 1
done

# Step 7: コンテナ状態を確認
print_header "Step 7: コンテナ状態を確認"

docker-compose ps

# Step 8: 接続テスト
print_header "Step 8: API 接続テスト"

# ヘルスチェック
HEALTH=$(curl -s http://localhost:8000/api/health)
if [[ $HEALTH == *"ok"* ]]; then
    print_success "API ヘルスチェック: OK"
else
    print_error "API ヘルスチェック: FAILED"
fi

# ダッシュボード概要
if curl -s http://localhost:8000/api/dashboard/summary > /dev/null 2>&1; then
    print_success "ダッシュボード API: OK"
else
    print_error "ダッシュボード API: FAILED"
fi

# Step 9: フロントエンド確認
print_header "Step 9: フロントエンド接続テスト"

if curl -s http://localhost:3000 > /dev/null 2>&1; then
    print_success "フロントエンド: OK"
else
    print_error "フロントエンド: FAILED"
fi

# Step 10: サンプルデータをインポート（オプション）
print_header "Step 10: サンプルデータをインポート（オプション）"

read -p "サンプルデータをインポートしますか？ (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # サンプルCSVを作成
    cat > sample_data.csv << 'EOF'
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
テック企業A,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器,AI品質検査自動化,画像認識AIによる検査自動化で人員を20%削減,50000000,80000000,13,"品質向上,省人化,効率化"
グリーン企業B,鈴木花子,2005,100,1億円,関西,大阪府,リサイクル業,廃棄物処理,食品リサイクルプラットフォーム,飲食店の余剰食材をマッチング,40000000,60000000,13,"廃棄削減,環境対応"
DX企業C,佐藤次郎,2015,30,3000万円,関東,神奈川県,情報通信,ソフトウェア,クラウドERP開発,低コストクラウドERPシステム,60000000,100000000,12,"DX推進,市場開拓"
EOF
    
    # CSVをアップロード
    curl -X POST "http://localhost:8000/api/companies/bulk-upload" \
        -F "file=@sample_data.csv" > /dev/null 2>&1
    
    if [ $? -eq 0 ]; then
        print_success "サンプルデータをインポートしました"
    else
        print_error "サンプルデータのインポートに失敗"
    fi
else
    print_warning "サンプルデータのインポートをスキップ"
fi

# 完了
print_header "セットアップが完了しました！"

echo ""
echo -e "${GREEN}次のステップ:${NC}"
echo ""
echo "1. フロントエンドにアクセス:"
echo -e "   ${BLUE}http://localhost:3000${NC}"
echo ""
echo "2. API 仕様書を確認:"
echo -e "   ${BLUE}http://localhost:8000/docs${NC}"
echo ""
echo "3. ログを確認:"
echo -e "   ${BLUE}docker-compose logs -f${NC}"
echo ""
echo "4. コンテナを停止:"
echo -e "   ${BLUE}docker-compose down${NC}"
echo ""
echo "5. コンテナを再起動:"
echo -e "   ${BLUE}docker-compose restart${NC}"
echo ""
echo "詳細は README.md と docs/QUICKSTART.md を参照してください。"
echo ""
