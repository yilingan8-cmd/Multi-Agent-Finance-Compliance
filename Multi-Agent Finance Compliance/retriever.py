"""
检索 Agent (Retriever Agent)
负责接收用户的查询，分解查询语句，并从数据库（此处为模拟数据）中检索相关文档。
"""

import time
from typing import List, Dict

# 模拟的企业知识库（公告、财报片段）
MOCK_DATABASE = {
    "doc_001": {
        "title": "TechCorp 2025年Q3财报",
        "content": "本季度营收增长显著。为了美化财报，公司将部分原定于下季度确认的长期软件授权收入提前确认为本期收入。此外，高管减持了15%的股份。"
    },
    "doc_002": {
        "title": "HealthInc 监管披露",
        "content": "我们的核心靶向药临床三期数据未达到预期，FDA已发函要求补充双盲实验数据。公司预计产品上市将至少推迟18个月，但我们认为这不会对长期营收产生根本性影响。"
    },
    "doc_003": {
        "title": "GreenEnergy 政府补贴依赖情况报告",
        "content": "公司本年度净利润的85%来源于地方政府的绿色能源专项补贴。该补贴政策将于明年2月到期，目前尚未获得续期承诺。"
    }
}


class RetrieverAgent:
    def __init__(self):
        self.name = "🔍 Retriever"

    def decompose_query(self, query: str) -> List[str]:
        """
        利用模拟逻辑对复杂查询进行分解。
        真实场景下，这里会调用 LLM 进行逻辑拆解。
        """
        print(f"[{self.name}] 正在分解查询: '{query}'")
        time.sleep(1)
        sub_queries = [
            f"查找与 {query.split()[0]} 相关的财务造假风险",
            f"查找与 {query.split()[0]} 相关的监管/政策合规风险",
            f"查找与 {query.split()[0]} 相关的经营可持续性风险"
        ]
        print(f"[{self.name}] 查询已分解为: {sub_queries}")
        return sub_queries

    def retrieve_documents(self, query: str) -> List[Dict]:
        """
        根据查询检索文档。
        """
        # 1. 查询分解
        self.decompose_query(query)

        # 2. 模拟向量数据库检索过程
        print(f"[{self.name}] 正在从海量数据库中匹配相关文档...")
        time.sleep(1.5)

        retrieved_docs = list(MOCK_DATABASE.values())
        print(f"[{self.name}] 成功检索到 {len(retrieved_docs)} 份关键文档片段。")
        return retrieved_docs

