from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime


# ========== Company関連 ==========

class CompanyCreate(BaseModel):
    """企業作成時のリクエストスキーマ"""
    company_name: str
    representative: Optional[str] = None
    founding_year: Optional[int] = None
    employee_count: Optional[int] = None
    capital: Optional[str] = None
    region: str
    prefecture: str
    industry_major: str
    industry_minor: Optional[str] = None


class CompanyResponse(BaseModel):
    """企業情報のレスポンススキーマ"""
    id: int
    company_name: str
    representative: Optional[str] = None
    founding_year: Optional[int] = None
    employee_count: Optional[int] = None
    capital: Optional[str] = None
    region: str
    prefecture: str
    industry_major: str
    industry_minor: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    business_plans: List['BusinessPlanResponse'] = []

    class Config:
        from_attributes = True


# ========== BusinessPlan関連 ==========

class BusinessPlanCreate(BaseModel):
    """事業計画作成時のリクエストスキーマ"""
    company_id: int
    plan_title: str
    plan_description: Optional[str] = None
    classification_type: str
    asset_light: Optional[bool] = False
    is_platform: Optional[bool] = False
    requires_human_labor: Optional[bool] = True
    ai_applicable: Optional[bool] = False
    subsidy_amount: Optional[int] = None
    total_investment: Optional[int] = None
    adopted_round: Optional[int] = None
    expected_outcomes: Optional[str] = None


class BusinessPlanResponse(BaseModel):
    """事業計画情報のレスポンススキーマ"""
    id: int
    company_id: int
    plan_title: str
    plan_description: Optional[str] = None
    classification_type: str
    asset_light: bool
    is_platform: bool
    requires_human_labor: bool
    ai_applicable: bool
    subsidy_amount: Optional[int] = None
    total_investment: Optional[int] = None
    adopted_round: Optional[int] = None
    expected_outcomes: Optional[str] = None
    innovation_score: Optional[float] = None
    feasibility_score: Optional[float] = None
    success_probability: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ========== Challenge関連 ==========

class ChallengeCreate(BaseModel):
    """課題作成時のリクエストスキーマ"""
    challenge_name: str
    challenge_description: Optional[str] = None
    impact_year: int
    impact_quarter: int
    perspective: str  # 人、もの、金
    category: Optional[str] = None
    ai_solvable: bool = False
    ai_solution_type: Optional[str] = None
    is_regulatory: bool = True
    response_cost_min: Optional[int] = None
    response_cost_max: Optional[int] = None


class ChallengeResponse(BaseModel):
    """課題情報のレスポンススキーマ"""
    id: int
    challenge_name: str
    challenge_description: Optional[str] = None
    impact_year: int
    impact_quarter: int
    perspective: str
    category: Optional[str] = None
    ai_solvable: bool
    ai_solution_type: Optional[str] = None
    is_regulatory: bool
    response_cost_min: Optional[int] = None
    response_cost_max: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ========== 分析結果スキーマ ==========

class RegionalAnalysis(BaseModel):
    """地域別分析結果"""
    region: str
    total_companies: int = Field(..., description="企業数")
    total_subsidies: int = Field(..., description="補助金総額")
    avg_subsidy: float = Field(..., description="平均補助金額")
    avg_success_probability: float = Field(..., description="平均成功確度")
    industries: Dict[str, int] = Field(default_factory=dict, description="産業別内訳")
    classifications: Dict[str, int] = Field(default_factory=dict, description="分類別内訳")


class IndustryAnalysis(BaseModel):
    """産業別分析結果"""
    industry_major: str
    total_companies: int = Field(..., description="企業数")
    total_subsidies: int = Field(..., description="補助金総額")
    avg_subsidy: float = Field(..., description="1社平均補助金")
    avg_success_probability: float = Field(..., description="平均成功確度")
    regions: Dict[str, int] = Field(default_factory=dict, description="地域別内訳")


class ClassificationStats(BaseModel):
    """分類別統計"""
    classification_type: str
    count: int = Field(..., description="企業数")
    percentage: float = Field(..., description="全体割合")
    avg_subsidy: float = Field(..., description="平均補助金額")
    avg_success_probability: float = Field(..., description="平均成功確度")
    regions: Dict[str, int] = Field(default_factory=dict, description="地域別内訳")
    industries: Dict[str, int] = Field(default_factory=dict, description="産業別内訳")


# ========== 課題ランキング ==========

class ChallengeRankingItem(BaseModel):
    """課題ランキング項目"""
    rank: int = Field(..., description="優先順位")
    challenge_id: int
    challenge_name: str
    perspective: str = Field(..., description="視点（人/もの/金）")
    description: Optional[str] = None
    affected_companies: int = Field(..., description="影響企業数")
    avg_impact_severity: float = Field(..., description="平均影響度（1-10）")
    avg_response_difficulty: float = Field(..., description="平均対応難度（1-10）")
    overall_impact_score: float = Field(..., description="総合インパクト度")
    ai_solvable: bool
    ai_solution_type: Optional[str] = None
    priority_level: str = Field(..., description="優先度（High/Medium/Low）")


# ========== ダッシュボード ==========

class PerspectiveCount(BaseModel):
    """視点別課題数"""
    人: int = 0
    もの: int = 0
    金: int = 0


class DashboardSummary(BaseModel):
    """ダッシュボード概要"""
    total_companies: int = Field(..., description="総企業数")
    total_subsidies: int = Field(..., description="補助金総額")
    avg_subsidy_per_company: float = Field(..., description="1社平均補助金")
    
    # 分類別分布
    classification_distribution: Dict[str, int] = Field(
        default_factory=dict,
        description="6分類別企業数"
    )
    
    # 地域別分布
    regional_distribution: Dict[str, int] = Field(
        default_factory=dict,
        description="地域別企業数"
    )
    
    # 産業別分布
    industry_distribution: Dict[str, int] = Field(
        default_factory=dict,
        description="産業別企業数"
    )
    
    # 成功確度
    avg_success_probability: float = Field(..., description="平均成功確度")
    
    # 課題関連
    total_challenges: int = Field(..., description="総課題数")
    ai_solvable_challenges: int = Field(..., description="AI解決可能課題数")
    challenges_by_perspective: PerspectiveCount = Field(
        default_factory=PerspectiveCount,
        description="視点別課題数"
    )


# ========== AI導入ロードマップ ==========

class RoadmapPhase(BaseModel):
    """ロードマップフェーズ"""
    phase: str = Field(..., description="フェーズ（Q1, Q2等）")
    challenges: List[str] = Field(..., description="該当課題リスト")
    priority_count: int = Field(..., description="High優先度課題数")


class ImplementationRoadmap(BaseModel):
    """実装ロードマップ"""
    total_ai_solvable: int = Field(..., description="AI解決可能課題総数")
    timeline: List[RoadmapPhase] = Field(..., description="フェーズ別計画")
    recommended_sequence: List[str] = Field(..., description="推奨実装順序")


# 更新：リレーション対応
CompanyResponse.model_rebuild()
BusinessPlanResponse.model_rebuild()