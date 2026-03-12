import re
from typing import Tuple, Dict
from collections import defaultdict


class BusinessClassificationService:
    """
    事業計画を6分類に自動分類するエンジン
    
    分類：
    1. platform - プラットフォーム型
    2. circular - リユース・循環型
    3. automation - 自動化・省人化
    4. dx - DX・デジタル化
    5. expansion - 多角化・事業拡大
    6. niche - ニッチ化・高付加価値化
    """

    def __init__(self):
        """キーワード辞書を初期化"""
        self.KEYWORDS = {
            "platform": [
                "プラットフォーム", "マッチング", "仲介", "ネットワーク",
                "ユーザー", "ベンダー", "供給者", "消費者", "エコシステム",
                "API", "連携", "統合", "シェアリング", "ギグエコノミー",
                "C2C", "B2C", "B2B", "手数料", "コミッション",
                "スケール", "拡張性", "ネットワーク効果", "相互作用",
                "フリマアプリ", "配車", "民泊", "クラウドファンディング",
                "求人", "人材", "マッチングサービス", "仲介手数料",
                "プラットフォーマー", "仲介業務", "多対多", "市場",
                "アグリゲーション", "統合型", "連携型", "ハブ機能"
            ],
            "circular": [
                "リユース", "再利用", "リサイクル", "循環", "サーキュラー",
                "廃棄物", "廃材", "中古", "リサイクル率", "資源循環",
                "環境", "エコ", "サステナビリティ", "持続可能",
                "環境配慮", "廃棄削減", "廃棄率", "未利用資源",
                "再生資源", "回収", "分別", "レンタル", "シェアリング",
                "レンタサイクル", "シェアリングエコノミー", "緑", "CO2",
                "カーボン", "グリーン", "フードロス", "食品廃棄",
                "パレット", "容器", "梱包", "リターナブル", "デポジット"
            ],
            "automation": [
                "自動化", "省人化", "RPA", "ロボット", "AI", "人工知能",
                "機械学習", "ディープラーニング", "IoT", "センサー",
                "自動", "効率化", "人員削減", "人手削減", "省力",
                "スマートファクトリー", "インダストリー4.0", "無人",
                "自動運転", "ロボットアーム", "プロセス自動化",
                "ワークフロー自動化", "マクロ", "スクリプト", "API自動化",
                "業務効率", "作業削減", "工数削減", "手作業削減",
                "自動検査", "自動品質管理", "不良品検出", "スクリーニング",
                "時間削減", "コスト削減", "オペレーション削減", "省人",
                "OCR", "自動認識", "パターン認識", "学習"
            ],
            "dx": [
                "デジタル化", "DX", "デジタルトランスフォーメーション",
                "クラウド", "SaaS", "クラウドシステム", "オンプレ",
                "システム化", "電子化", "ペーパーレス", "業務改革",
                "データ活用", "ビジネスインテリジェンス", "BI", "ダッシュボード",
                "可視化", "分析", "ビッグデータ", "データベース",
                "CRM", "ERP", "SCM", "WMS", "HCM",
                "基幹システム", "情報システム", "IT", "テレワーク",
                "オンラインサービス", "webサービス", "アプリケーション",
                "モバイルアプリ", "スマートフォン", "タブレット",
                "e-commerce", "オンラインショップ", "ネットショップ",
                "SNS", "動画配信", "ストリーミング", "API"
            ],
            "expansion": [
                "多角化", "新規事業", "事業拡大", "市場開拓", "新市場",
                "地域展開", "国際展開", "海外進出", "グローバル",
                "新製品", "新サービス", "拡張", "拡大", "成長",
                "スケールアップ", "スケーリング", "拡張性", "スケール",
                "市場", "顧客", "ターゲット", "セグメント", "層",
                "BtoB", "BtoC", "D2C", "直販", "卸売",
                "小売", "流通", "チャネル", "パートナー", "加盟店",
                "フランチャイズ", "ライセンス", "代理店", "販売権",
                "M&A", "買収", "統合", "提携", "ジョイントベンチャー",
                "新規顧客", "既存顧客", "顧客拡大", "LTV"
            ],
            "niche": [
                "ニッチ", "高付加価値", "プレミアム", "高級", "高品質",
                "スペシャル", "限定", "オンリーワン", "ユニーク",
                "ターゲット", "セグメント", "層", "特定", "絞込",
                "ブランド", "ブランディング", "認知", "知名度",
                "差別化", "競争優位", "優位性", "強み", "特徴",
                "工芸", "伝統", "手作業", "職人", "技術",
                "価値", "高値", "プレミアム価格", "価格設定",
                "デザイン", "デザイナー", "意匠", "美的", "上質",
                "クラフト", "アート", "文化", "歴史", "こだわり",
                "カスタマイズ", "パーソナライズ", "オーダーメイド",
                "小ロット", "少量", "受注生産", "プロダクト"
            ]
        }

    def classify_business(
        self,
        plan_title: str,
        plan_description: str
    ) -> Tuple[str, Dict[str, float]]:
        """
        事業計画のタイトルと説明文から分類を判定
        
        Args:
            plan_title: 事業計画のタイトル
            plan_description: 事業計画の説明
        
        Returns:
            (分類キー, スコア辞書)
            例：("automation", {"automation": 85.0, "platform": 20.0, ...})
        """
        # テキストを正規化
        combined_text = f"{plan_title} {plan_description}".lower()
        combined_text = self._normalize_text(combined_text)

        # 各分類のスコアを計算
        scores = self._calculate_scores(combined_text)

        # 最高スコアの分類を取得
        if not scores or max(scores.values()) == 0:
            # キーワードマッチがない場合はデフォルト
            classification = "expansion"
            scores = {k: 0.0 for k in self.KEYWORDS.keys()}
            scores[classification] = 50.0
        else:
            classification = max(scores, key=scores.get)

        return classification, scores

    def _normalize_text(self, text: str) -> str:
        """
        テキストを正規化（小文字化、特殊文字除去など）
        """
        # 全角英数字を半角に
        text = text.replace("ー", "")
        # 複数スペースを単一に
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def _calculate_scores(self, text: str) -> Dict[str, float]:
        """
        各分類のスコアを計算
        スコア = マッチしたキーワード数 × 基本スコア（ボーナス含む）
        """
        scores = {}

        for classification, keywords in self.KEYWORDS.items():
            match_count = 0

            for keyword in keywords:
                # キーワードが含まれている回数をカウント
                # 単語境界で正確にマッチさせる
                pattern = rf"\b{re.escape(keyword)}\b"
                matches = len(re.findall(pattern, text))
                match_count += matches

            # スコア計算：マッチ数 × 10（0-100スケール）
            # マッチ数が多いほどスコアが高い
            score = min(match_count * 10, 100.0)
            scores[classification] = score

        return scores

    def get_classification_display_name(self, classification_key: str) -> str:
        """
        分類キーを日本語の表示名に変換
        """
        display_names = {
            "platform": "プラットフォーム型",
            "circular": "リユース・循環型",
            "automation": "自動化・省人化",
            "dx": "DX・デジタル化",
            "expansion": "多角化・事業拡大",
            "niche": "ニッチ化・高付加価値化"
        }
        return display_names.get(classification_key, "未分類")

    def get_classification_description(self, classification_key: str) -> str:
        """
        分類の説明を取得
        """
        descriptions = {
            "platform": "複数のステークホルダーを仲介するネットワークビジネス。成功要因：ネットワーク効果、スケーラビリティ、手数料モデル。",
            "circular": "廃棄物や未利用資源を新たな価値に変換する事業。成功要因：環境意識、サプライチェーン構築、顧客教育。",
            "automation": "AI・RPA・IoTで業務を自動化し人員削減を実現。成功要因：技術選択、ROI計算、導入スピード。",
            "dx": "既存業務をデジタル化して新たな価値を創出。成功要因：ユーザー教育、段階的導入、データ活用。",
            "expansion": "新規市場開拓や事業領域の拡大。成功要因：市場調査、資金確保、人材確保。",
            "niche": "特定層に絞った高付加価値製品・サービスを提供。成功要因：ターゲット明確化、ブランド構築、品質維持。"
        }
        return descriptions.get(classification_key, "説明なし")

    def get_success_probability(self, classification_key: str) -> float:
        """
        分類別の平均成功確度を取得
        """
        probabilities = {
            "platform": 75.0,
            "circular": 65.0,
            "automation": 80.0,
            "dx": 78.0,
            "expansion": 55.0,
            "niche": 62.0
        }
        return probabilities.get(classification_key, 60.0)

    def add_keywords(self, classification_key: str, new_keywords: list):
        """
        分類にキーワードを追加（カスタマイズ用）
        """
        if classification_key in self.KEYWORDS:
            self.KEYWORDS[classification_key].extend(new_keywords)

    def remove_keyword(self, classification_key: str, keyword: str):
        """
        分類からキーワードを削除（カスタマイズ用）
        """
        if classification_key in self.KEYWORDS:
            if keyword in self.KEYWORDS[classification_key]:
                self.KEYWORDS[classification_key].remove(keyword)
