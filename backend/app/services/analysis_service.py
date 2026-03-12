from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Dict
from backend.app.models.business import Company, BusinessPlan
from backend.app.schemas.business_schema import (
    RegionalAnalysis, IndustryAnalysis, ClassificationStats
)


class AnalysisService:
    """
    事業データの分析エンジン
    地域別・産業別・分類別の統計と勝利パターン抽出を提供
    """

    # 8地域の定義
    REGIONS = {
        "北海道": ["北海道"],
        "東北": ["青森県", "岩手県", "宮城県", "秋田県", "山形県", "福島県"],
        "関東": ["茨城県", "栃木県", "群馬県", "埼玉県", "千葉県", "東京都", 
                "神奈川県", "新潟県", "山梨県", "長野県", "静岡県"],
        "中部": ["富山県", "石川県", "岐阜県", "愛知県", "三重県"],
        "近畿": ["福井県", "滋賀県", "京都府", "大阪府", "兵庫県", "奈良県", "和歌山県"],
        "中国": ["鳥取県", "島根県", "岡山県", "広島県", "山口県"],
        "四国": ["徳島県", "香川県", "愛媛県", "高知県"],
        "九州・沖縄": ["福岡県", "佐賀県", "長崎県", "熊本県", "大分県", "宮崎県", 
                   "鹿児島県", "沖縄県"]
    }

    def get_regional_analysis(self, db: Session) -> List[RegionalAnalysis]:
        """
        地域別分析を実行
        
        Returns:
            地域ごとの統計情報リスト
        """
        results = []

        for region_name, prefectures in self.REGIONS.items():
            # この地域の企業を取得
            companies = db.query(Company).filter(
                Company.prefecture.in_(prefectures)
            ).all()

            if not companies:
                continue

            company_ids = [c.id for c in companies]

            # 補助金情報を取得
            plans = db.query(BusinessPlan).filter(
                BusinessPlan.company_id.in_(company_ids)
            ).all()

            if not plans:
                continue

            # 統計計算
            total_subsidies = sum(p.subsidy_amount or 0 for p in plans)
            avg_subsidy = total_subsidies / len(plans) if plans else 0
            avg_success = sum(
                p.success_probability or 0 for p in plans
            ) / len(plans) if plans else 0

            # 産業別内訳
            industries = {}
            for company in companies:
                industry = company.industry_major
                industries[industry] = industries.get(industry, 0) + 1

            # 分類別内訳
            classifications = {}
            for plan in plans:
                cls = plan.classification_type
                classifications[cls] = classifications.get(cls, 0) + 1

            results.append(RegionalAnalysis(
                region=region_name,
                total_companies=len(companies),
                total_subsidies=int(total_subsidies),
                avg_subsidy=avg_subsidy,
                avg_success_probability=avg_success,
                industries=industries,
                classifications=classifications
            ))

        return sorted(results, key=lambda x: x.total_companies, reverse=True)

    def get_industry_analysis(self, db: Session) -> List[IndustryAnalysis]:
        """
        産業別分析を実行
        
        Returns:
            業種ごとの統計情報リスト（TOP 18業種）
        """
        # 業種ごとの企業をグループ化
        industry_groups = db.query(Company.industry_major).distinct().all()
        
        results = []

        for (industry_major,) in industry_groups:
            if not industry_major:
                continue

            # この業種の企業を取得
            companies = db.query(Company).filter(
                Company.industry_major == industry_major
            ).all()

            company_ids = [c.id for c in companies]

            # 補助金情報を取得
            plans = db.query(BusinessPlan).filter(
                BusinessPlan.company_id.in_(company_ids)
            ).all()

            if not plans:
                continue

            # 統計計算
            total_subsidies = sum(p.subsidy_amount or 0 for p in plans)
            avg_subsidy = total_subsidies / len(plans) if plans else 0
            avg_success = sum(
                p.success_probability or 0 for p in plans
            ) / len(plans) if plans else 0

            # 地域別内訳
            regions = {}
            for company in companies:
                region = company.region
                regions[region] = regions.get(region, 0) + 1

            results.append(IndustryAnalysis(
                industry_major=industry_major,
                total_companies=len(companies),
                total_subsidies=int(total_subsidies),
                avg_subsidy=avg_subsidy,
                avg_success_probability=avg_success,
                regions=regions
            ))

        # 補助金総額でソート（降順）
        return sorted(
            results,
            key=lambda x: x.total_subsidies,
            reverse=True
        )[:18]

    def get_classification_analysis(self, db: Session) -> List[ClassificationStats]:
        """
        分類別統計を取得
        
        Returns:
            6分類ごとの統計情報リスト
        """
        # 全事業計画を取得
        all_plans = db.query(BusinessPlan).all()

        if not all_plans:
            return []

        total_plans = len(all_plans)

        # 分類別にグループ化
        classification_groups: Dict[str, List[BusinessPlan]] = {}
        for plan in all_plans:
            cls = plan.classification_type
            if cls not in classification_groups:
                classification_groups[cls] = []
            classification_groups[cls].append(plan)

        results = []

        for classification_type, plans in classification_groups.items():
            if not plans:
                continue

            # 企業IDを取得
            company_ids = list(set(p.company_id for p in plans))
            companies = db.query(Company).filter(
                Company.id.in_(company_ids)
            ).all()

            # 統計計算
            total_subsidies = sum(p.subsidy_amount or 0 for p in plans)
            avg_subsidy = total_subsidies / len(plans) if plans else 0
            avg_success = sum(
                p.success_probability or 0 for p in plans
            ) / len(plans) if plans else 0
            percentage = (len(companies) / len(
                db.query(Company).all()
            )) * 100 if db.query(Company).all() else 0

            # 地域別内訳
            regions = {}
            for company in companies:
                region = company.region
                regions[region] = regions.get(region, 0) + 1

            # 産業別内訳
            industries = {}
            for company in companies:
                industry = company.industry_major
                industries[industry] = industries.get(industry, 0) + 1

            results.append(ClassificationStats(
                classification_type=classification_type,
                count=len(companies),
                percentage=percentage,
                avg_subsidy=avg_subsidy,
                avg_success_probability=avg_success,
                regions=regions,
                industries=industries
            ))

        return sorted(results, key=lambda x: x.count, reverse=True)

    def get_winning_pattern_summary(self, db: Session) -> Dict:
        """
        勝利パターンを抽出
        成功確度70%以上の事業から共通パターンを抽出
        
        Returns:
            勝利パターンの要約
        """
        # 成功確度70%以上の事業計画を取得
        winning_plans = db.query(BusinessPlan).filter(
            BusinessPlan.success_probability >= 70.0
        ).all()

        if not winning_plans:
            return {
                "total_winning_plans": 0,
                "winning_rate": 0.0,
                "patterns": {}
            }

        # 企業情報を取得
        company_ids = [p.company_id for p in winning_plans]
        winning_companies = db.query(Company).filter(
            Company.id.in_(company_ids)
        ).all()

        # パターン分析
        classification_dist = {}
        region_dist = {}
        industry_dist = {}

        for plan in winning_plans:
            cls = plan.classification_type
            classification_dist[cls] = classification_dist.get(cls, 0) + 1

        for company in winning_companies:
            region = company.region
            region_dist[region] = region_dist.get(region, 0) + 1

            industry = company.industry_major
            industry_dist[industry] = industry_dist.get(industry, 0) + 1

        # 全体から勝利パターンの割合を計算
        total_plans = db.query(BusinessPlan).count()
        winning_rate = (len(winning_plans) / total_plans * 100) if total_plans > 0 else 0

        return {
            "total_winning_plans": len(winning_plans),
            "winning_rate": round(winning_rate, 2),
            "patterns": {
                "classifications": classification_dist,
                "regions": region_dist,
                "industries": industry_dist
            },
            "average_success_probability": round(
                sum(p.success_probability or 0 for p in winning_plans) / len(winning_plans),
                2
            ) if winning_plans else 0,
            "total_subsidies": sum(p.subsidy_amount or 0 for p in winning_plans),
            "avg_subsidy_per_winning_plan": round(
                sum(p.subsidy_amount or 0 for p in winning_plans) / len(winning_plans),
                2
            ) if winning_plans else 0
        }

    def get_company_count_by_classification(self, db: Session) -> Dict[str, int]:
        """
        分類別の企業数を取得（ダッシュボード用）
        """
        plans = db.query(BusinessPlan).all()
        
        result = {}
        for plan in plans:
            cls = plan.classification_type
            result[cls] = result.get(cls, 0) + 1
        
        return result

    def get_company_count_by_region(self, db: Session) -> Dict[str, int]:
        """
        地域別の企業数を取得（ダッシュボード用）
        """
        companies = db.query(Company).all()
        
        result = {}
        for company in companies:
            region = company.region
            result[region] = result.get(region, 0) + 1
        
        return result

    def get_company_count_by_industry(self, db: Session) -> Dict[str, int]:
        """
        産業別の企業数を取得（ダッシュボード用）
        """
        companies = db.query(Company).all()
        
        result = {}
        for company in companies:
            industry = company.industry_major
            result[industry] = result.get(industry, 0) + 1
        
        return result
