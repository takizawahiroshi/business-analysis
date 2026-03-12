from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Company(Base):
    """企業マスタ"""
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False, index=True)
    representative = Column(String(255))
    founding_year = Column(Integer)
    employee_count = Column(Integer)
    capital = Column(String(100))
    
    # 地域情報
    region = Column(String(50), nullable=False, index=True)  # 北海道、東北、関東など
    prefecture = Column(String(50), nullable=False, index=True)
    
    # 産業分類
    industry_major = Column(String(100), nullable=False, index=True)  # 大分類
    industry_minor = Column(String(100), index=True)  # 中分類
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # リレーション
    business_plans = relationship("BusinessPlan", back_populates="company")
    challenges = relationship("CompanyChallenge", back_populates="company")


class BusinessPlan(Base):
    """事業計画情報"""
    __tablename__ = "business_plans"
    
    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False, index=True)
    
    # 事業計画概要
    plan_title = Column(String(255), nullable=False)
    plan_description = Column(Text)
    
    # 分類（6種類に分けたカテゴリ）
    classification_type = Column(String(100), nullable=False, index=True)
    # プラットフォーム型、リユース・循環型、自動化・省人化、
    # DX・デジタル化、多角化・事業拡大、ニッチ化・高付加価値化
    
    # ビジネスモデル特性
    asset_light = Column(Boolean, default=False)  # 無在庫・軽資産
    is_platform = Column(Boolean, default=False)  # プラットフォーム型
    requires_human_labor = Column(Boolean, default=True)  # 人的労働が必要
    ai_applicable = Column(Boolean, default=False)  # AI適用可能性
    
    # 補助金情報
    subsidy_amount = Column(Integer)  # 補助金額
    total_investment = Column(Integer)  # 総投資額
    
    # 採択日時
    adopted_round = Column(Integer)  # 第何回公募か
    adopted_date = Column(DateTime)
    
    # 事業期間
    business_start_date = Column(DateTime)
    business_end_date = Column(DateTime)
    
    # 期待される成果（キーワード）
    expected_outcomes = Column(Text)  # カンマ区切り
    
    # スコアリング
    innovation_score = Column(Float)  # 革新性スコア（0-100）
    feasibility_score = Column(Float)  # 実現性スコア
    success_probability = Column(Float)  # 成功確度（0-100）
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # リレーション
    company = relationship("Company", back_populates="business_plans")


class Challenge(Base):
    """2026年・2027年問題マスタ"""
    __tablename__ = "challenges"
    
    id = Column(Integer, primary_key=True)
    challenge_name = Column(String(255), nullable=False, unique=True, index=True)
    challenge_description = Column(Text)
    
    # 影響時期
    impact_year = Column(Integer)  # 2026, 2027, など
    impact_quarter = Column(Integer)  # 1-4
    
    # 影響の視点
    perspective = Column(String(50), nullable=False)  # 人、もの、金
    
    # 影響カテゴリ
    category = Column(String(100))
    # 人材不足、スキル不足、人件費増加、
    # 在庫管理、サプライチェーン、品質基準、
    # 資金調達、現金化、投資コスト、等々
    
    ai_solvable = Column(Boolean, default=False)  # AI解決可能か
    ai_solution_type = Column(String(100))  # RPA, 分析, 予測, 自動化、等
    
    # 規制・制度の有無
    is_regulatory = Column(Boolean, default=True)
    
    # 一般的な対応コスト（予想）
    response_cost_min = Column(Integer)  # 最小対応コスト
    response_cost_max = Column(Integer)  # 最大対応コスト
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # リレーション
    company_challenges = relationship("CompanyChallenge", back_populates="challenge")


class CompanyChallenge(Base):
    """企業が直面する具体的な課題"""
    __tablename__ = "company_challenges"
    
    id = Column(Integer, primary_key=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False, index=True)
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False, index=True)
    
    # この企業にとっての影響度
    impact_severity = Column(Integer)  # 1-10スケール
    # 対応難度
    response_difficulty = Column(Integer)  # 1-10スケール
    
    # 対応状況
    is_addressed = Column(Boolean, default=False)
    response_status = Column(String(50))  # 未対応、準備中、対応済み
    
    # 対応予定日
    response_date = Column(DateTime)
    
    # 想定対応コスト
    estimated_cost = Column(Integer)
    
    # メモ
    notes = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # リレーション
    company = relationship("Company", back_populates="challenges")
    challenge = relationship("Challenge", back_populates="company_challenges")
