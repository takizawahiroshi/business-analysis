import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool
from backend.app.models.business import Base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://business_user:business_password@localhost:5432/business_analysis"
)

engine = create_engine(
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
    """依存性注入用ジェネレータ"""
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
    """初期化用統合関数"""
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
