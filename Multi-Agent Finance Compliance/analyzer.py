"""
分析 Agent (Analyzer Agent)
负责对检索到的文档进行深度分析（CoT 推理），提取合规风险并进行逻辑验证。
"""

import time
from typing import List, Dict


class AnalyzerAgent:
    def __init__(self):
        self.name = "🧠 Analyzer"

    def analyze(self, documents: List[Dict]) -> List[Dict]:
        """
        利用思维链（Chain of Thought）模拟提取文档中的风险点。
        """
        print(f"[{self.name}] 开始审阅文档，启动思维链 (CoT) 推理提取风险点...")
        time.sleep(1)

        risks = []
        for doc in documents:
            title = doc["title"]
            content = doc["content"]

            # 模拟 LLM 思考过程
            if "提前确认" in content:
                print(
                    f"[{self.name}] 思考过程: 在 {title} 中发现 '提前确认收入'，这违反了权责发生制，存在财务粉饰和审计合规风险。")
                risks.append({
                    "entity": "TechCorp",
                    "risk_type": "财务合规风险",
                    "severity": "高 (High)",
                    "details": "提前确认长期授权收入，存在操纵利润嫌疑；伴随高管减持，涉嫌内幕交易避险。"
                })

            if "FDA已发函" in content:
                print(
                    f"[{self.name}] 思考过程: 在 {title} 中发现 'FDA要求补充数据'，管理层淡化了严重性，存在信息披露误导风险。")
                risks.append({
                    "entity": "HealthInc",
                    "risk_type": "监管披露风险",
                    "severity": "极高 (Critical)",
                    "details": "FDA发函要求补充临床数据导致上市推迟18个月，但管理层信披过于乐观，存在误导投资者的合规风险。"
                })

            if "补贴政策" in content:
                print(f"[{self.name}] 思考过程: 在 {title} 中发现 '净利润85%来自即将到期的补贴'，存在持续经营能力风险。")
                risks.append({
                    "entity": "GreenEnergy",
                    "risk_type": "政策依存与经营风险",
                    "severity": "中等 (Medium)",
                    "details": "严重依赖单一政府补贴，且政策即将到期未续期，未来盈利能力存在重大不确定性。"
                })
            time.sleep(0.5)

        return risks

    def cross_validate_clauses(self, risks: List[Dict]) -> List[Dict]:
        """
        对提取出来的风险点进行条款交叉验证，过滤误报或合并相似项。
        """
        print(f"[{self.name}] 正在进行条款交叉验证，比对监管法条库...")
        time.sleep(1.5)
        # 模拟验证过程：增加法条引用
        for risk in risks:
            if risk["risk_type"] == "财务合规风险":
                risk["legal_basis"] = "违反《企业会计准则第14号——收入》确认原则"
            elif risk["risk_type"] == "监管披露风险":
                risk["legal_basis"] = "违反证券法关于信息披露'真实、准确、完整'的规定"
            else:
                risk["legal_basis"] = "需在招股书/年报中进行重大风险提示"

        print(f"[{self.name}] 交叉验证完成，共确认 {len(risks)} 项有效合规风险。")
        return risks

