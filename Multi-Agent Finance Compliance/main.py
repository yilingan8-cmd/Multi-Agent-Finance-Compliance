"""
主流程与消息总线 (Main Orchestrator)
负责调度 Retriever, Analyzer, Writer 三个 Agent 协同工作。
"""

import time

try:
    from colorama import Fore, Style, init

    init(autoreset=True)
except ImportError:
    # 简单的 mock 以防止没有安装 colorama 时报错
    class MockColor:
        def __getattr__(self, name): return ""


    Fore = MockColor()
    Style = MockColor()

from retriever import RetrieverAgent
from analyzer import AnalyzerAgent
from writer import WriterAgent


def print_separator(title: str):
    print(f"\n{Fore.CYAN}{'=' * 20} {title} {'=' * 20}{Style.RESET_ALL}")


def run_compliance_pipeline(query: str):
    print_separator("启动多 Agent 合规审查流水线")
    print(f"{Fore.YELLOW}任务目标: {query}{Style.RESET_ALL}\n")

    # 实例化 Agents
    retriever = RetrieverAgent()
    analyzer = AnalyzerAgent()
    writer = WriterAgent()

    # 1. 检索阶段 (Retrieve)
    print(f"{Fore.GREEN}[Message Bus] 呼叫 Retriever Agent...{Style.RESET_ALL}")
    documents = retriever.retrieve_documents(query)

    # 2. 分析与验证阶段 (Analyze & Validate)
    print(f"\n{Fore.GREEN}[Message Bus] 将检索到的文档转交 Analyzer Agent...{Style.RESET_ALL}")
    raw_risks = analyzer.analyze(documents)
    validated_risks = analyzer.cross_validate_clauses(raw_risks)

    # 3. 撰写与复审阶段 (Write & Review)
    print(f"\n{Fore.GREEN}[Message Bus] 将验证后的风险数据转交 Writer Agent...{Style.RESET_ALL}")
    report_draft = writer.draft_report(validated_risks)
    final_report = writer.review_and_refine(report_draft)

    # 4. 任务完成
    print_separator("流水线执行完毕，生成最终合规报告")
    print(final_report)


if __name__ == "__main__":
    # 模拟分析师在系统界面的输入
    user_query = "扫描重点关注池企业（TechCorp, HealthInc, GreenEnergy）近期的潜在合规与经营风险"

    start_time = time.time()
    run_compliance_pipeline(user_query)
    end_time = time.time()

    print(
        f"\n{Fore.MAGENTA}✨ 报告生成完成！总耗时: {end_time - start_time:.2f} 秒 (相比人工 8 小时，效率提升数千倍){Style.RESET_ALL}")
