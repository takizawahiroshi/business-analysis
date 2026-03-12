# Windows PowerShell 完全自動セットアップスクリプト
# 使用方法: powershell -ExecutionPolicy Bypass -File auto-setup-windows.ps1

# 管理者権限確認
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] 'Administrator')) {
    Write-Host "このスクリプトは管理者権限で実行してください" -ForegroundColor Red
    exit 1
}

# プロジェクトパス
$projectPath = "C:\Users\hiroshi_takizawa\business-analysis"
Set-Location $projectPath

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Windows PowerShell 自動セットアップ" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: ディレクトリ構造を作成
Write-Host "【Step 1】ディレクトリ構造を作成中..." -ForegroundColor Yellow

$dirs = @(
    "backend\app\models",
    "backend\app\schemas",
    "backend\app\services",
    "backend\app\database"
)

foreach ($dir in $dirs) {
    New-Item -ItemType Directory -Path $dir -Force | Out-Null
}

# 初期化ファイル
@() | Out-File "backend\app\__init__.py" -Encoding UTF8 -Force
@() | Out-File "backend\app\services\__init__.py" -Encoding UTF8 -Force
@() | Out-File "backend\app\database\__init__.py" -Encoding UTF8 -Force

Write-Host "✓ ディレクトリ構造を作成しました" -ForegroundColor Green
Write-Host ""

# Step 2: db.py を作成
Write-Host "【Step 2】実装ファイルを作成中..." -ForegroundColor Yellow

$dbContent = @'
import os
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool
from backend.app.models.business import Base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://business_user:business_password@localhost:5432/business_analysis"
)

engine: Engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=False
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_db() -> Session:
    """依存性注入用のジェネレータ"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """すべてのテーブルを作成"""
    Base.metadata.create_all(bind=engine)
    print("✓ All tables created successfully")


def drop_tables():
    """すべてのテーブルを削除"""
    Base.metadata.drop_all(bind=engine)
    print("✓ All tables dropped")


def init_db():
    """初期化用の統合関数"""
    drop_tables()
    create_tables()


def test_connection():
    """データベース接続確認"""
    try:
        with engine.connect() as connection:
            result = connection.execute("SELECT 1")
            print("✓ Database connection successful")
            return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False
'@

$dbContent | Out-File "backend\app\database\db.py" -Encoding UTF8 -Force
Write-Host "✓ db.py を作成しました" -ForegroundColor Green

# Step 3: 残りのファイルをダウンロードフォルダからコピー
Write-Host ""
Write-Host "【Step 3】追加ファイルをコピー中..." -ForegroundColor Yellow

$downloadDir = "$env:USERPROFILE\Downloads"
$filesToCopy = @(
    @{src = "$downloadDir\02_business_schema.py"; dst = "backend\app\schemas\business_schema.py"},
    @{src = "$downloadDir\03_classification_service.py"; dst = "backend\app\services\classification_service.py"},
    @{src = "$downloadDir\04_analysis_service.py"; dst = "backend\app\services\analysis_service.py"},
    @{src = "$downloadDir\05_challenge_ranking_service.py"; dst = "backend\app\services\challenge_ranking_service.py"}
)

$missingFiles = @()

foreach ($file in $filesToCopy) {
    if (Test-Path $file.src) {
        Copy-Item $file.src -Destination $file.dst -Force
        Write-Host "✓ $(Split-Path $file.dst -Leaf) をコピーしました" -ForegroundColor Green
    } else {
        Write-Host "⚠ $(Split-Path $file.src -Leaf) が見つかりません（ダウンロードが必要）" -ForegroundColor Yellow
        $missingFiles += $file.dst
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Host ""
    Write-Host "【重要】以下のファイルをダウンロードしてください：" -ForegroundColor Red
    Write-Host ""
    Write-Host "  1. 02_business_schema.py" -ForegroundColor White
    Write-Host "  2. 03_classification_service.py" -ForegroundColor White
    Write-Host "  3. 04_analysis_service.py" -ForegroundColor White
    Write-Host "  4. 05_challenge_ranking_service.py" -ForegroundColor White
    Write-Host ""
    Write-Host "  ダウンロード後、以下のコマンドを実行してください：" -ForegroundColor Yellow
    Write-Host ""
    Write-Host '  Copy-Item "C:\Users\hiroshi_takizawa\Downloads\02_business_schema.py" -Destination "backend\app\schemas\business_schema.py" -Force' -ForegroundColor Cyan
    Write-Host '  Copy-Item "C:\Users\hiroshi_takizawa\Downloads\03_classification_service.py" -Destination "backend\app\services\classification_service.py" -Force' -ForegroundColor Cyan
    Write-Host '  Copy-Item "C:\Users\hiroshi_takizawa\Downloads\04_analysis_service.py" -Destination "backend\app\services\analysis_service.py" -Force' -ForegroundColor Cyan
    Write-Host '  Copy-Item "C:\Users\hiroshi_takizawa\Downloads\05_challenge_ranking_service.py" -Destination "backend\app\services\challenge_ranking_service.py" -Force' -ForegroundColor Cyan
    Write-Host ""
    
    Read-Host "ファイルをコピーしたら、Enter キーを押してください"
}

# Step 4: .env ファイルを作成
Write-Host ""
Write-Host "【Step 4】環境ファイルを作成中..." -ForegroundColor Yellow

$envContent = @"
DATABASE_URL=postgresql://business_user:business_password@postgres:5432/business_analysis
SQLALCHEMY_TRACK_MODIFICATIONS=False
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true
REACT_APP_API_URL=http://localhost:8000/api
ENVIRONMENT=development
"@

$envContent | Out-File ".env" -Encoding UTF8 -Force
Write-Host "✓ .env ファイルを作成しました" -ForegroundColor Green

# Step 5: Docker を起動
Write-Host ""
Write-Host "【Step 5】Docker を起動中..." -ForegroundColor Yellow
Write-Host "（初回は 10～15 分かかります）" -ForegroundColor Gray
Write-Host ""

docker-compose up -d

if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Docker 起動に失敗しました" -ForegroundColor Red
    docker-compose logs backend
    exit 1
}

Write-Host "✓ Docker コンテナを起動しました" -ForegroundColor Green

# Step 6: API が起動するまで待機
Write-Host ""
Write-Host "【Step 6】API の起動を待機中..." -ForegroundColor Yellow

Start-Sleep -Seconds 3

$apiStarted = $false
for ($i = 1; $i -le 60; $i++) {
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8000/api/health" -ErrorAction SilentlyContinue
        if ($response.StatusCode -eq 200) {
            Write-Host "✓ API が起動しました" -ForegroundColor Green
            $apiStarted = $true
            break
        }
    } catch { }
    
    Write-Host "." -NoNewline -ForegroundColor Gray
    Start-Sleep -Seconds 1
}

Write-Host ""

if (-NOT $apiStarted) {
    Write-Host "✗ API の起動がタイムアウトしました" -ForegroundColor Red
    Write-Host ""
    Write-Host "ログを確認："
    Write-Host "  docker-compose logs backend" -ForegroundColor Cyan
    exit 1
}

# Step 7: 確認
Write-Host ""
Write-Host "【Step 7】動作確認..." -ForegroundColor Yellow

# コンテナ状態
Write-Host ""
Write-Host "コンテナ状態:" -ForegroundColor Cyan
docker-compose ps

# ダッシュボード概要
try {
    $summary = Invoke-WebRequest -Uri "http://localhost:8000/api/dashboard/summary" -ErrorAction SilentlyContinue | ConvertFrom-Json
    Write-Host ""
    Write-Host "✓ API が正常に動作しています" -ForegroundColor Green
    Write-Host "  - 企業数: $($summary.total_companies)" -ForegroundColor Cyan
    Write-Host "  - 補助金総額: ¥$($summary.total_subsidies)" -ForegroundColor Cyan
} catch {
    Write-Host "⚠ API の確認に失敗しました" -ForegroundColor Yellow
}

# Step 8: 完了
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✓ セットアップが完了しました" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "アクセス URL:" -ForegroundColor Green
Write-Host ""
Write-Host "  フロントエンド：" -ForegroundColor White
Write-Host "    http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "  API ドキュメント（Swagger）：" -ForegroundColor White
Write-Host "    http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host ""
Write-Host "  API ヘルスチェック：" -ForegroundColor White
Write-Host "    http://localhost:8000/api/health" -ForegroundColor Cyan
Write-Host ""

Write-Host "よく使うコマンド:" -ForegroundColor Green
Write-Host ""
Write-Host "  ログを確認：" -ForegroundColor White
Write-Host "    docker-compose logs -f backend" -ForegroundColor Cyan
Write-Host ""
Write-Host "  コンテナを再起動：" -ForegroundColor White
Write-Host "    docker-compose restart" -ForegroundColor Cyan
Write-Host ""
Write-Host "  完全リセット：" -ForegroundColor White
Write-Host "    docker-compose down -v" -ForegroundColor Cyan
Write-Host ""

# ブラウザを開く
$openBrowser = Read-Host "ブラウザでダッシュボードを開きますか？ (y/n)"
if ($openBrowser -eq "y" -or $openBrowser -eq "Y") {
    Start-Process "http://localhost:3000"
}

Write-Host ""
Write-Host "本番運用開始まで、あと 2 つの手順："
Write-Host ""
Write-Host "1. サンプルデータをテスト（WINDOWS_QUICK_SETUP.md 参照）" -ForegroundColor White
Write-Host "2. 実データをインポート（CSV フォーマットは data_schema.md 参照）" -ForegroundColor White
Write-Host ""
