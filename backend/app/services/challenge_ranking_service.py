from sqlalchemy.orm import Session
from typing import List, Dict, Tuple
from backend.app.models.business import Company, BusinessPlan, Challenge, CompanyChallenge
from backend.app.schemas.business_schema import ChallengeRankingItem, ImplementationRoadmap, RoadmapPhase


class ChallengeRankingService:
    """
    2026年・2027年問題のランキング化と分析エンジン
    
    20視点の課題：
    - 人（7項目）：人材不足、スキル不足、給与上昇、離職、組織文化、リーダーシップ、働き方改革
    - もの（7項目）：サプライチェーン、在庫管理、品質基準、環境規制、製品開発、生産能力、物流
    - 金（6項目）：資金調達、CF悪化、投資コスト、利益率低下、返済負担、税務・コンプライアンス
    """

    def __init__(self):
        """20個の課題を定義"""
        self.CHALLENGE_PERSPECTIVES = {
            "人": [
                {
                    "id": 1,
                    "name": "人材不足・採用困難",
                    "description": "少子化による人口減、転職市場の活発化で採用が困難に",
                    "year": 2026,
                    "quarter": 1,
                    "ai_solvable": True,
                    "ai_solution": "採用管理システム、人材マッチングAI"
                },
                {
                    "id": 2,
                    "name": "スキル不足・育成困難",
                    "description": "デジタルスキル・新技術習得の遅れ",
                    "year": 2026,
                    "quarter": 1,
                    "ai_solvable": True,
                    "ai_solution": "AI教育プラットフォーム、適応学習"
                },
                {
                    "id": 3,
                    "name": "給与・人件費上昇",
                    "description": "最低賃金上昇、有給休暇取得義務化",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": False,
                    "ai_solution": "規制対応が必須（AI解決不可）"
                },
                {
                    "id": 4,
                    "name": "離職・定着困難",
                    "description": "エンゲージメント低下、キャリア開発要望",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": True,
                    "ai_solution": "従業員分析、離職予測"
                },
                {
                    "id": 5,
                    "name": "組織文化変革",
                    "description": "リモート勤務、多様性への対応",
                    "year": 2026,
                    "quarter": 3,
                    "ai_solvable": True,
                    "ai_solution": "エンゲージメント測定、コミュニケーション支援"
                },
                {
                    "id": 6,
                    "name": "リーダーシップ不足",
                    "description": "経営層の世代交代、後継者育成の遅れ",
                    "year": 2027,
                    "quarter": 1,
                    "ai_solvable": False,
                    "ai_solution": "人的資質が必須（AI補助は可能）"
                },
                {
                    "id": 7,
                    "name": "働き方改革対応",
                    "description": "同一労働同一賃金、36協定対応",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": True,
                    "ai_solution": "勤務管理システム、シフト最適化"
                }
            ],
            "もの": [
                {
                    "id": 8,
                    "name": "サプライチェーン混乱",
                    "description": "地政学リスク、気候変動による調達難",
                    "year": 2026,
                    "quarter": 1,
                    "ai_solvable": True,
                    "ai_solution": "需要予測、在庫最適化"
                },
                {
                    "id": 9,
                    "name": "在庫管理・廃棄",
                    "description": "需要変動への対応、廃棄コスト増加",
                    "year": 2026,
                    "quarter": 1,
                    "ai_solvable": True,
                    "ai_solution": "需要予測AI、在庫最適化"
                },
                {
                    "id": 10,
                    "name": "品質基準引き上げ",
                    "description": "消費者ニーズ高度化、規制強化",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": True,
                    "ai_solution": "品質検査自動化、欠陥予測"
                },
                {
                    "id": 11,
                    "name": "環境規制対応",
                    "description": "カーボンニュートラル、廃棄物削減",
                    "year": 2026,
                    "quarter": 3,
                    "ai_solvable": True,
                    "ai_solution": "エネルギー管理、排出量追跡"
                },
                {
                    "id": 12,
                    "name": "製品開発速度",
                    "description": "市場変化への対応スピード加速要求",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": True,
                    "ai_solution": "市場データ分析、トレンド予測"
                },
                {
                    "id": 13,
                    "name": "生産能力限界",
                    "description": "需要増加への対応、設備投資",
                    "year": 2027,
                    "quarter": 1,
                    "ai_solvable": False,
                    "ai_solution": "物理的制約が強い（AI補助は可能）"
                },
                {
                    "id": 14,
                    "name": "物流コスト上昇",
                    "description": "燃料費・運賃上昇、ドライバー不足",
                    "year": 2026,
                    "quarter": 3,
                    "ai_solvable": True,
                    "ai_solution": "ルート最適化、配車管理"
                }
            ],
            "金": [
                {
                    "id": 15,
                    "name": "資金調達困難",
                    "description": "金利上昇、投資家心理の変化",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": False,
                    "ai_solution": "外部環境因（AI解決不可）"
                },
                {
                    "id": 16,
                    "name": "キャッシュフロー悪化",
                    "description": "売上変動、支払期間の短縮化",
                    "year": 2026,
                    "quarter": 2,
                    "ai_solvable": True,
                    "ai_solution": "CF予測、資金計画最適化"
                },
                {
                    "id": 17,
                    "name": "投資コスト増加",
                    "description": "設備・システム投資の増加",
                    "year": 2026,
                    "quarter": 3,
                    "ai_solvable": True,
                    "ai_solution": "ROI分析、投資配分最適化"
                },
                {
                    "id": 18,
                    "name": "利益率低下",
                    "description": "競争激化、コスト上昇圧力",
                    "year": 2026,
                    "quarter": 3,
                    "ai_solvable": True,
                    "ai_solution": "価格最適化、コスト分析"
                },
                {
                    "id": 19,
                    "name": "返済負担",
                    "description": "補助金返却、ローン返済開始",
                    "year": 2027,
                    "quarter": 1,
                    "ai_solvable": False,
                    "ai_solution": "金銭的義務が固定（AI解決不可）"
                },
                {
                    "id": 20,
                    "name": "税務・コンプライアンス",
                    "description": "インボイス、ESG報告、サイバー保険義務化",
                    "year": 2026,
                    "quarter": 4,
                    "ai_solvable": True,
                    "ai_solution": "コンプライアンス自動化、監査AI"
                }
            ]
        }

    def calculate_challenge_ranking(self, db: Session) -> List[ChallengeRankingItem]:
        """
        課題をインパクト度でランキング
        
        インパクト度スコア = (影響企業数 × 0.3) + (平均影響度 × 10) + (対応難度 × 8)
        """
        ranking_items = []
        rank = 1

        all_companies = db.query(Company).all()
        if not all_companies:
            return []

        total_companies = len(all_companies)

        # 各視点の課題を処理
        for perspective, challenges in self.CHALLENGE_PERSPECTIVES.items():
            for challenge_data in challenges:
                # 影響企業数（簡易：全企業の一定割合と仮定）
                # 実務では、CompanyChallengeテーブルから集計すべき
                affected_ratio = {
                    1: 0.9,  # 人材不足：90%の企業が影響
                    2: 0.84,  # スキル不足：84%
                    3: 0.95,  # 給与上昇：95%
                    4: 0.8,   # 離職：80%
                    5: 0.7,   # 組織文化：70%
                    6: 0.6,   # リーダーシップ：60%
                    7: 0.85,  # 働き方改革：85%
                    8: 0.75,  # サプライチェーン：75%
                    9: 0.8,   # 在庫管理：80%
                    10: 0.7,  # 品質基準：70%
                    11: 0.65, # 環境規制：65%
                    12: 0.72, # 製品開発：72%
                    13: 0.4,  # 生産能力：40%
                    14: 0.68, # 物流：68%
                    15: 0.5,  # 資金調達：50%
                    16: 0.78, # CF悪化：78%
                    17: 0.7,  # 投資コスト：70%
                    18: 0.82, # 利益率低下：82%
                    19: 0.6,  # 返済負担：60%
                    20: 0.75  # 税務：75%
                }

                affected_companies = int(total_companies * affected_ratio.get(challenge_data["id"], 0.5))
                avg_impact_severity = self._estimate_impact_severity(challenge_data["id"])
                avg_response_difficulty = self._estimate_response_difficulty(challenge_data["id"])

                # インパクト度スコア計算
                impact_score = (
                    affected_companies * 0.3 +
                    avg_impact_severity * 10 +
                    avg_response_difficulty * 8
                )

                # 優先度の判定
                if impact_score >= 200:
                    priority = "High"
                elif impact_score >= 100:
                    priority = "Medium"
                else:
                    priority = "Low"

                ranking_items.append(ChallengeRankingItem(
                    rank=rank,
                    challenge_id=challenge_data["id"],
                    challenge_name=challenge_data["name"],
                    perspective=perspective,
                    description=challenge_data["description"],
                    affected_companies=affected_companies,
                    avg_impact_severity=avg_impact_severity,
                    avg_response_difficulty=avg_response_difficulty,
                    overall_impact_score=impact_score,
                    ai_solvable=challenge_data["ai_solvable"],
                    ai_solution_type=challenge_data["ai_solution"],
                    priority_level=priority
                ))
                rank += 1

        # インパクト度でソート
        ranking_items.sort(key=lambda x: x.overall_impact_score, reverse=True)

        # ランク番号を再付与
        for idx, item in enumerate(ranking_items, 1):
            item.rank = idx

        return ranking_items

    def get_ai_solvable_challenges(self, db: Session) -> Dict:
        """
        AI解決可能な課題をサマリー
        """
        ranking = self.calculate_challenge_ranking(db)

        ai_solvable = [c for c in ranking if c.ai_solvable]
        ai_not_solvable = [c for c in ranking if not c.ai_solvable]

        return {
            "total_challenges": len(ranking),
            "ai_solvable_count": len(ai_solvable),
            "ai_not_solvable_count": len(ai_not_solvable),
            "solvable_rate": round((len(ai_solvable) / len(ranking) * 100), 2) if ranking else 0,
            "ai_solvable_challenges": [
                {
                    "rank": c.rank,
                    "challenge_name": c.challenge_name,
                    "perspective": c.perspective,
                    "ai_solution_type": c.ai_solution_type,
                    "priority_level": c.priority_level
                }
                for c in ai_solvable[:10]  # TOP 10
            ],
            "high_priority_ai_solvable": [
                c.challenge_name for c in ai_solvable if c.priority_level == "High"
            ]
        }

    def get_implementation_roadmap(self, db: Session) -> Dict:
        """
        AI導入ロードマップを作成
        2026年Q1～2027年Q4の段階的実装計画
        """
        ranking = self.calculate_challenge_ranking(db)
        ai_solvable = [c for c in ranking if c.ai_solvable]

        # フェーズ別に課題を分類
        phases = {
            "2026-Q1": {"challenges": [], "priority_count": 0},
            "2026-Q2": {"challenges": [], "priority_count": 0},
            "2026-Q3": {"challenges": [], "priority_count": 0},
            "2026-Q4": {"challenges": [], "priority_count": 0},
            "2027-Q1": {"challenges": [], "priority_count": 0}
        }

        for challenge in ai_solvable:
            # 影響時期に基づいてフェーズを決定
            if challenge.perspective == "人":
                phase_key = "2026-Q1"
            elif challenge.perspective == "もの":
                phase_key = "2026-Q2"
            else:  # 金
                phase_key = "2026-Q3"

            if phase_key in phases:
                phases[phase_key]["challenges"].append(challenge.challenge_name)
                if challenge.priority_level == "High":
                    phases[phase_key]["priority_count"] += 1

        # ロードマップを構築
        roadmap_phases = []
        for phase_key, data in phases.items():
            if data["challenges"]:
                roadmap_phases.append(RoadmapPhase(
                    phase=phase_key,
                    challenges=data["challenges"],
                    priority_count=data["priority_count"]
                ))

        # 推奨実装順序（優先度とインパクト度）
        recommended = [
            c.challenge_name for c in ai_solvable
            if c.priority_level == "High"
        ][:5]  # 最初の5つ

        return {
            "total_ai_solvable": len(ai_solvable),
            "timeline": [p.model_dump() for p in roadmap_phases],
            "recommended_sequence": recommended,
            "estimated_total_investment": self._estimate_total_investment(ai_solvable)
        }

    def _estimate_impact_severity(self, challenge_id: int) -> float:
        """
        課題の影響度を推定（1-10スケール）
        """
        severity_map = {
            1: 9.0,   # 人材不足
            2: 8.0,   # スキル不足
            3: 8.5,   # 給与上昇
            4: 7.5,   # 離職
            5: 6.5,   # 組織文化
            6: 7.0,   # リーダーシップ
            7: 7.5,   # 働き方改革
            8: 8.0,   # サプライチェーン
            9: 7.5,   # 在庫管理
            10: 7.0,  # 品質基準
            11: 6.5,  # 環境規制
            12: 7.0,  # 製品開発
            13: 8.0,  # 生産能力
            14: 7.5,  # 物流
            15: 8.5,  # 資金調達
            16: 8.5,  # CF悪化
            17: 7.5,  # 投資コスト
            18: 8.0,  # 利益率低下
            19: 7.5,  # 返済負担
            20: 6.5   # 税務
        }
        return severity_map.get(challenge_id, 7.0)

    def _estimate_response_difficulty(self, challenge_id: int) -> float:
        """
        課題の対応難度を推定（1-10スケール）
        """
        difficulty_map = {
            1: 6.8,   # 人材不足
            2: 7.0,   # スキル不足
            3: 2.0,   # 給与上昇（対応困難）
            4: 6.5,   # 離職
            5: 7.5,   # 組織文化
            6: 8.0,   # リーダーシップ（対応困難）
            7: 6.0,   # 働き方改革
            8: 8.0,   # サプライチェーン
            9: 6.5,   # 在庫管理
            10: 7.0,  # 品質基準
            11: 7.5,  # 環境規制
            12: 6.5,  # 製品開発
            13: 9.0,  # 生産能力（対応困難）
            14: 6.0,  # 物流
            15: 8.5,  # 資金調達（対応困難）
            16: 6.5,  # CF悪化
            17: 6.0,  # 投資コスト
            18: 6.5,  # 利益率低下
            19: 8.5,  # 返済負担（対応困難）
            20: 5.5   # 税務
        }
        return difficulty_map.get(challenge_id, 6.5)

    def _estimate_total_investment(self, challenges: List[ChallengeRankingItem]) -> int:
        """
        AI導入に必要な総投資額を推定
        """
        # 簡易推定：High優先度課題×5000万、Medium優先度×3000万
        total = 0
        for challenge in challenges:
            if challenge.priority_level == "High":
                total += 50000000
            elif challenge.priority_level == "Medium":
                total += 30000000
            else:
                total += 10000000

        return total
