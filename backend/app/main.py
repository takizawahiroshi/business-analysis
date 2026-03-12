from fastapi import FastAPI, Depends, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import csv
import io

from backend.app.database.db import get_db, create_tables
from backend.app.models.business import Company, BusinessPlan, Challenge, CompanyChallenge
from backend.app.services.classification_service import BusinessClassificationService
from backend.app.services.analysis_service import AnalysisService
from backend.app.services.challenge_ranking_service import ChallengeRankingService
from backend.app.schemas.business_schema import (
    CompanyResponse, BusinessPlanResponse, CompanyCreate, BusinessPlanCreate,
    RegionalAnalysis, IndustryAnalysis, ClassificationStats, DashboardSummary,
    ChallengeRankingItem, ChallengeResponse, ChallengeCreate
)

# アプリ初期化
app = FastAPI(
    title="Business Strategy Analysis API",
    version="1.0.0",
    description="事業再構築補助金データの分析・可視化API"
)

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# サービスインスタンス化
classification_service = BusinessClassificationService()
analysis_service = AnalysisService()
challenge_service = ChallengeRankingService()


@app.on_event("startup")
async def startup_event():
    """アプリ起動時にテーブルを作成"""
    create_tables()
    print("Database tables created successfully")


# ======== 企業・事業計画API ========

@app.post("/api/companies/bulk-upload", response_model=dict)
async def bulk_upload_companies(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    CSVで企業データを一括アップロード
    
    CSV形式:
    company_name, representative, founding_year, employee_count, capital,
    region, prefecture, industry_major, industry_minor,
    plan_title, plan_description, subsidy_amount, total_investment,
    adopted_round, expected_outcomes
    """
    
    try:
        contents = await file.read()
        stream = io.StringIO(contents.decode("utf-8"))
        reader = csv.DictReader(stream)
        
        companies_created = 0
        plans_created = 0
        errors = []
        
        for row_idx, row in enumerate(reader, 2):
            try:
                # 企業を作成または取得
                company = db.query(Company).filter(
                    Company.company_name == row["company_name"],
                    Company.prefecture == row["prefecture"]
                ).first()
                
                if not company:
                    company = Company(
                        company_name=row["company_name"],
                        representative=row.get("representative"),
                        founding_year=int(row["founding_year"]) if row.get("founding_year") else None,
                        employee_count=int(row["employee_count"]) if row.get("employee_count") else None,
                        capital=row.get("capital"),
                        region=row["region"],
                        prefecture=row["prefecture"],
                        industry_major=row["industry_major"],
                        industry_minor=row.get("industry_minor")
                    )
                    db.add(company)
                    db.flush()
                    companies_created += 1
                
                # 事業計画を作成
                plan_title = row.get("plan_title", "新規事業")
                plan_desc = row.get("plan_description", "")
                
                # 自動分類
                class_key, scores = classification_service.classify_business(
                    plan_title, plan_desc
                )
                
                plan = BusinessPlan(
                    company_id=company.id,
                    plan_title=plan_title,
                    plan_description=plan_desc,
                    classification_type=class_key,
                    subsidy_amount=int(row["subsidy_amount"]) if row.get("subsidy_amount") else None,
                    total_investment=int(row["total_investment"]) if row.get("total_investment") else None,
                    adopted_round=int(row["adopted_round"]) if row.get("adopted_round") else None,
                    expected_outcomes=row.get("expected_outcomes"),
                    # スコアから成功確度を推定
                    success_probability=max(scores.values()) if scores else 50.0
                )
                db.add(plan)
                plans_created += 1
            
            except Exception as e:
                errors.append(f"Row {row_idx}: {str(e)}")
        
        db.commit()
        
        return {
            "status": "success",
            "companies_created": companies_created,
            "plans_created": plans_created,
            "errors": errors if errors else []
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/companies", response_model=List[CompanyResponse])
async def list_companies(
    skip: int = 0,
    limit: int = 100,
    region: str = None,
    industry: str = None,
    db: Session = Depends(get_db)
):
    """企業一覧を取得（フィルタ対応）"""
    query = db.query(Company)
    
    if region:
        query = query.filter(Company.region == region)
    if industry:
        query = query.filter(Company.industry_major == industry)
    
    return query.offset(skip).limit(limit).all()


@app.get("/api/companies/{company_id}", response_model=CompanyResponse)
async def get_company(company_id: int, db: Session = Depends(get_db)):
    """企業詳細を取得"""
    company = db.query(Company).filter(Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


# ======== 分析API ========

@app.get("/api/analysis/regional", response_model=List[RegionalAnalysis])
async def get_regional_analysis(db: Session = Depends(get_db)):
    """地域別分析を実行"""
    return analysis_service.get_regional_analysis(db)


@app.get("/api/analysis/industry", response_model=List[IndustryAnalysis])
async def get_industry_analysis(db: Session = Depends(get_db)):
    """産業別分析を実行"""
    return analysis_service.get_industry_analysis(db)


@app.get("/api/analysis/classification", response_model=List[ClassificationStats])
async def get_classification_analysis(db: Session = Depends(get_db)):
    """分類別統計を取得"""
    return analysis_service.get_classification_analysis(db)


@app.get("/api/analysis/winning-patterns", response_model=dict)
async def get_winning_patterns(db: Session = Depends(get_db)):
    """勝ちやすいパターンを分析"""
    return analysis_service.get_winning_pattern_summary(db)


@app.get("/api/dashboard/summary", response_model=DashboardSummary)
async def get_dashboard_summary(db: Session = Depends(get_db)):
    """ダッシュボード概要を取得"""
    
    total_companies = db.query(Company).count()
    
    # 分類別分布
    classifications_stats = analysis_service.get_classification_analysis(db)
    class_dist = {s.classification_type: s.count for s in classifications_stats}
    
    # 地域別分布
    regional_stats = analysis_service.get_regional_analysis(db)
    region_dist = {r.region: r.total_companies for r in regional_stats}
    
    # 産業別分布
    industry_stats = analysis_service.get_industry_analysis(db)
    industry_dist = {i.industry_major: i.total_companies for i in industry_stats}
    
    # 補助金関連
    plans = db.query(BusinessPlan).all()
    total_subsidies = sum(p.subsidy_amount or 0 for p in plans)
    avg_subsidy = total_subsidies / len(plans) if plans else 0
    avg_success = sum(p.success_probability or 0 for p in plans) / len(plans) if plans else 0
    
    # 課題関連
    total_challenges = db.query(Challenge).count()
    ai_solvable_challenges = db.query(Challenge).filter(Challenge.ai_solvable == True).count()
    
    perspective_count = {
        "人": len(challenge_service.CHALLENGE_PERSPECTIVES.get("人", [])),
        "もの": len(challenge_service.CHALLENGE_PERSPECTIVES.get("もの", [])),
        "金": len(challenge_service.CHALLENGE_PERSPECTIVES.get("金", []))
    }
    
    return DashboardSummary(
        total_companies=total_companies,
        total_subsidies=total_subsidies,
        avg_subsidy_per_company=avg_subsidy,
        classification_distribution=class_dist,
        regional_distribution=region_dist,
        industry_distribution=industry_dist,
        avg_success_probability=avg_success,
        total_challenges=total_challenges,
        ai_solvable_challenges=ai_solvable_challenges,
        challenges_by_perspective=perspective_count
    )


# ======== 課題・ランキングAPI ========

@app.get("/api/challenges/ranking", response_model=List[ChallengeRankingItem])
async def get_challenge_ranking(db: Session = Depends(get_db)):
    """課題をインパクト度でランキング"""
    return challenge_service.calculate_challenge_ranking(db)


@app.get("/api/challenges/ai-solvable", response_model=dict)
async def get_ai_solvable_challenges(db: Session = Depends(get_db)):
    """AI解決可能な課題をサマリー"""
    return challenge_service.get_ai_solvable_challenges(db)


@app.get("/api/challenges/implementation-roadmap", response_model=dict)
async def get_implementation_roadmap(db: Session = Depends(get_db)):
    """AI導入ロードマップ"""
    return challenge_service.get_implementation_roadmap(db)


# ======== ヘルスチェック ========

@app.get("/api/health")
async def health_check():
    """APIのヘルスチェック"""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
