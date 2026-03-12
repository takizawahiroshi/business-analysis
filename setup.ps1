# 事業戦略分析プラットフォーム 自動セットアップスクリプト (Windows)
# 使用方法: powershell -ExecutionPolicy Bypass -File setup.ps1

# 管理者権限確認
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] 'Administrator')) {
    Write-Host "このスクリプトは管理者権限で実行してください" -ForegroundColor Red
    exit 1
}

# 関数定義
function Print-Header {
    param([string]$Text)
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host $Text -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
}

function Print-Success {
    param([string]$Text)
    Write-Host "✓ $Text" -ForegroundColor Green
}

function Print-Error {
    param([string]$Text)
    Write-Host "✗ $Text" -ForegroundColor Red
}

function Print-Warning {
    param([string]$Text)
    Write-Host "⚠ $Text" -ForegroundColor Yellow
}

# Step 0: 前提条件確認
Print-Header "Step 0: 前提条件確認"

# Docker確認
try {
    $dockerVersion = docker --version 2>$null
    Print-Success "Docker がインストール済み ($dockerVersion)"
} catch {
    Print-Error "Docker がインストールされていません"
    exit 1
}

# Docker Compose確認
try {
    $composeVersion = docker-compose --version 2>$null
    Print-Success "Docker Compose がインストール済み ($composeVersion)"
} catch {
    Print-Error "Docker Compose がインストールされていません"
    exit 1
}

# Git確認
try {
    $gitVersion = git --version 2>$null
    Print-Success "Git がインストール済み ($gitVersion)"
} catch {
    Print-Warning "Git がインストールされていません（オプション）"
}

# Step 1: プロジェクトディレクトリ構造を作成
Print-Header "Step 1: プロジェクトディレクトリ構造を作成"

$dirs = @(
    "backend\app\models",
    "backend\app\schemas",
    "backend\app\services",
    "backend\app\database",
    "frontend\src\components",
    "frontend\src\services",
    "frontend\src\types",
    "frontend\src\public",
    "docs"
)

foreach ($dir in $dirs) {
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
}
Print-Success "ディレクトリ構造を作成"

# 初期化ファイル
New-Item -ItemType File -Path "backend\app\__init__.py" -Force | Out-Null
Print-Success "初期化ファイルを作成"

# Step 2: 環境変数ファイルを設定
Print-Header "Step 2: 環境変数ファイルを設定"

if (-NOT (Test-Path ".env")) {
    @'
DATABASE_URL=postgresql://business_user:business_password@postgres:5432/business_analysis
SQLALCHEMY_TRACK_MODIFICATIONS=False
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true
REACT_APP_API_URL=http://localhost:8000/api
ENVIRONMENT=development
'@ | Out-File -FilePath ".env" -Encoding UTF8
    Print-Success ".env ファイルを作成"
} else {
    Print-Warning ".env ファイルは既に存在します（スキップ）"
}

# Step 3: .gitignore を作成
Print-Header "Step 3: .gitignore ファイルを作成"

if (-NOT (Test-Path ".gitignore")) {
    @'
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
'@ | Out-File -FilePath ".gitignore" -Encoding UTF8
    Print-Success ".gitignore ファイルを作成"
} else {
    Print-Warning ".gitignore ファイルは既に存在します（スキップ）"
}

# Step 4: Docker イメージをビルド
Print-Header "Step 4: Docker イメージをビルド"

Print-Warning "Docker イメージをビルド中（5～10分かかります）..."
Write-Host ""

docker-compose build

if ($LASTEXITCODE -eq 0) {
    Print-Success "Docker イメージのビルドが完了"
} else {
    Print-Error "Docker イメージのビルドに失敗"
    exit 1
}

# Step 5: コンテナを起動
Print-Header "Step 5: コンテナを起動"

docker-compose up -d

if ($LASTEXITCODE -eq 0) {
    Print-Success "コンテナが起動しました"
} else {
    Print-Error "コンテナの起動に失敗"
    exit 1
}

# Step 6: DB が起動するまで待機
Print-Header "Step 6: データベースが起動するまで待機"

$dbReady = $false
for ($i = 1; $i -le 30; $i++) {
    try {
        $result = docker-compose exec postgres pg_isready -U business_user 2>$null
        if ($result -like "*accepting*") {
            Print-Success "PostgreSQL が起動しました"
            $dbReady = $true
            break
        }
    } catch {
        # Continue
    }
    
    if ($i -eq 30) {
        Print-Error "PostgreSQL の起動がタイムアウト"
        docker-compose logs postgres
        exit 1
    }
    
    Write-Host "待機中... ($i/30)" -ForegroundColor Yellow
    Start-Sleep -Seconds 1
}

# Step 7: API が起動するまで待機
Print-Header "Step 7: バックエンド API が起動するまで待機"

Start-Sleep -Seconds 3

$apiReady = $false
for ($i = 1; $i -le 30; $i++) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/api/health" -ErrorAction SilentlyContinue
        if ($response.StatusCode -eq 200) {
            Print-Success "バックエンド API が起動しました"
            $apiReady = $true
            break
        }
    } catch {
        # Continue
    }
    
    if ($i -eq 30) {
        Print-Error "バックエンド API の起動がタイムアウト"
        docker-compose logs backend
        exit 1
    }
    
    Write-Host "API起動待機中... ($i/30)" -ForegroundColor Yellow
    Start-Sleep -Seconds 1
}

# Step 8: コンテナ状態を確認
Print-Header "Step 8: コンテナ状態を確認"

docker-compose ps

# Step 9: API 接続テスト
Print-Header "Step 9: API 接続テスト"

try {
    $health = Invoke-WebRequest -Uri "http://localhost:8000/api/health" -ErrorAction SilentlyContinue
    Print-Success "API ヘルスチェック: OK"
} catch {
    Print-Error "API ヘルスチェック: FAILED"
}

try {
    $dashboard = Invoke-WebRequest -Uri "http://localhost:8000/api/dashboard/summary" -ErrorAction SilentlyContinue
    Print-Success "ダッシュボード API: OK"
} catch {
    Print-Error "ダッシュボード API: FAILED"
}

# Step 10: フロントエンド確認
Print-Header "Step 10: フロントエンド接続テスト"

try {
    $frontend = Invoke-WebRequest -Uri "http://localhost:3000" -ErrorAction SilentlyContinue
    Print-Success "フロントエンド: OK"
} catch {
    Print-Error "フロントエンド: FAILED（起動中の可能性があります。1-2分待機してください）"
}

# Step 11: サンプルデータをインポート（オプション）
Print-Header "Step 11: サンプルデータをインポート（オプション）"

$response = Read-Host "サンプルデータをインポートしますか？ (y/n)"
if ($response -eq "y" -or $response -eq "Y") {
    $csvContent = @'
company_name,representative,founding_year,employee_count,capital,region,prefecture,industry_major,industry_minor,plan_title,plan_description,subsidy_amount,total_investment,adopted_round,expected_outcomes
テック企業A,山田太郎,2010,50,5000万円,関東,東京都,製造業,電子機器,AI品質検査自動化,画像認識AIによる検査自動化で人員を20%削減,50000000,80000000,13,"品質向上,省人化,効率化"
グリーン企業B,鈴木花子,2005,100,1億円,関西,大阪府,リサイクル業,廃棄物処理,食品リサイクルプラットフォーム,飲食店の余剰食材をマッチング,40000000,60000000,13,"廃棄削減,環境対応"
DX企業C,佐藤次郎,2015,30,3000万円,関東,神奈川県,情報通信,ソフトウェア,クラウドERP開発,低コストクラウドERPシステム,60000000,100000000,12,"DX推進,市場開拓"
'@
    
    $csvContent | Out-File -FilePath "sample_data.csv" -Encoding UTF8
    
    try {
        $form = @{
            file = Get-Item "sample_data.csv"
        }
        Invoke-WebRequest -Uri "http://localhost:8000/api/companies/bulk-upload" `
            -Method POST `
            -Form $form `
            -ErrorAction SilentlyContinue | Out-Null
        
        Print-Success "サンプルデータをインポートしました"
    } catch {
        Print-Error "サンプルデータのインポートに失敗"
    }
} else {
    Print-Warning "サンプルデータのインポートをスキップ"
}

# 完了メッセージ
Print-Header "セットアップが完了しました！"

Write-Host ""
Write-Host "次のステップ:" -ForegroundColor Green
Write-Host ""
Write-Host "1. フロントエンドにアクセス:" -ForegroundColor White
Write-Host "   http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "2. API 仕様書を確認:" -ForegroundColor White
Write-Host "   http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. ログを確認:" -ForegroundColor White
Write-Host "   docker-compose logs -f" -ForegroundColor Cyan
Write-Host ""
Write-Host "4. コンテナを停止:" -ForegroundColor White
Write-Host "   docker-compose down" -ForegroundColor Cyan
Write-Host ""
Write-Host "5. コンテナを再起動:" -ForegroundColor White
Write-Host "   docker-compose restart" -ForegroundColor Cyan
Write-Host ""
Write-Host "詳細は README.md と docs/QUICKSTART.md を参照してください。" -ForegroundColor Yellow
Write-Host ""

# ブラウザを開く（オプション）
$openBrowser = Read-Host "フロントエンドをブラウザで開きますか？ (y/n)"
if ($openBrowser -eq "y" -or $openBrowser -eq "Y") {
    Start-Process "http://localhost:3000"
}
