"""
撰写 Agent (Writer Agent)
负责将结构化的分析结果转化为排版精良、具有专业措辞的合规评估报告，并自我复审。
"""

import time
from typing import List, Dict


class WriterAgent:
    def __init__(self):
        self.name = "✍️ Writer"

    def draft_report(self, analysis_results: List[Dict]) -> str:
        """
        根据结构化数据起草初版 Markdown 报告。
        """
        print(f"[{self.name}] 正在根据分析结果起草合规评估报告初稿...")
        time.sleep(1.5)

        report = "# 多维度标的公司合规风险预警报告\n\n"
        report += "**生成时间**：2026年5月\n"
        report += "**保密级别**：内部绝密 (Internal Confidential)\n"
        report += "---\n\n"
        report += "## 核心风险摘要 (Executive Summary)\n\n"

        for idx, risk in enumerate(analysis_results, 1):
            report += f"### {idx}. {risk['entity']} - {risk['risk_type']}\n"
            report += f"* **严重程度**: {risk['severity']}\n"
            report += f"* **风险详情**: {risk['details']}\n"
            report += f"* **合规依据/违反法条**: {risk['legal_basis']}\n\n"

        return report

    def review_and_refine(self, draft: str) -> str:
        """
        模拟对报告进行格式审查和语气润色。
        """
        print(f"[{self.name}] 正在对报告进行复审与专业用词润色...")
        time.sleep(1)

        # 添加免责声明并优化排版
        disclaimer = (
            "\n---\n"
            "**【系统免责声明】**\n"
            "> 本报告由 Multi-Agent AI 系统自动生成，仅供投行内部分析师参考。最终合规判断需由具有执业资格的法务及保荐代表人核实。"
        )
        final_report = draft + disclaimer
        print(f"[{self.name}] 报告复审完毕，准备输出。\n")
        return final_report

