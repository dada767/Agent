import json
import re
from collections import Counter
from typing import List, Dict

# ======================
# 1. 定义评论数据（模拟真实电商评论）
# ======================
sample_comments = [
    "衣服质量很好，面料舒服，就是发货有点慢",
    "尺码偏小，穿不上，客服不理人",
    "物流超级快，衣服款式好看，很满意",
    "质量一般，洗了一次就变形了，不推荐",
    "衣服很合身，颜色和图片一样，好评",
    "发货慢死了，等了一个星期，质量还差",
    "客服态度很好，问题很快解决了，好评",
    "洗了缩水，做工粗糙，差评",
    "面料柔软，穿着舒服，推荐购买",
    "物流慢，客服不回消息，非常不满意"
]

# ======================
# 2. 定义各个 Agent 类（多Agent协作核心）
# 包含：采集Agent、清洗Agent、分析Agent、报告Agent
# ======================

class DataCollectAgent:
    """采集Agent：负责获取评论数据"""
    def collect(self) -> List[str]:
        print("📥 采集Agent：正在拉取评论数据...")
        return sample_comments

class CleanAgent:
    """清洗Agent：负责去重、去无效内容、预处理"""
    def clean(self, comments: List[str]) -> List[str]:
        print("🧹 清洗Agent：正在预处理评论...")
        cleaned = []
        for c in comments:
            # 去除多余空格、符号
            c = re.sub(r'\s+', ' ', c).strip()
            if len(c) > 5:  # 过滤过短的无效评论
                cleaned.append(c)
        return list(set(cleaned))  # 去重

class AnalyzeAgent:
    """分析Agent：情感分析 + 关键词提取 + 问题归类"""
    def __init__(self):
        self.positive_keywords = ["好", "满意", "舒服", "好看", "推荐", "好评", "合身"]
        self.negative_keywords = ["慢", "差", "小", "不理", "变形", "缩水", "粗糙", "差评", "不满意"]
        self.topic_keywords = {
            "质量": ["质量", "面料", "做工", "变形", "缩水", "粗糙"],
            "物流": ["发货", "物流", "慢"],
            "客服": ["客服", "理人", "态度", "回消息"],
            "尺码": ["尺码", "偏小", "合身"]
        }

    def analyze(self, comments: List[str]) -> Dict:
        print("🔍 分析Agent：正在执行情感与主题分析...")
        result = {
            "total": len(comments),
            "positive_count": 0,
            "negative_count": 0,
            "neutral_count": 0,
            "topic_distribution": Counter(),
            "comments_detail": []
        }

        for comment in comments:
            # 情感判断
            pos_score = sum(1 for k in self.positive_keywords if k in comment)
            neg_score = sum(1 for k in self.negative_keywords if k in comment)

            sentiment = "中性"
            if pos_score > neg_score:
                sentiment = "积极"
                result["positive_count"] += 1
            elif neg_score > pos_score:
                sentiment = "消极"
                result["negative_count"] += 1
            else:
                result["neutral_count"] += 1

            # 主题识别（质量/物流/客服/尺码）
            topics = []
            for topic, keywords in self.topic_keywords.items():
                if any(k in comment for k in keywords):
                    topics.append(topic)
                    result["topic_distribution"][topic] += 1

            result["comments_detail"].append({
                "content": comment,
                "sentiment": sentiment,
                "topics": topics
            })

        return result

class ReportAgent:
    """报告Agent：生成可视化运营报告"""
    def generate(self, analyze_result: Dict):
        print("📊 报告Agent：正在生成最终分析报告...\n")
        total = analyze_result["total"]

        print("=" * 60)
        print("           电商评论智能分析报告")
        print("=" * 60)
        print(f"总评论数：{total}")
        print(f"积极评论：{analyze_result['positive_count']}")
        print(f"消极评论：{analyze_result['negative_count']}")
        print(f"中性评论：{analyze_result['neutral_count']}")
        print("\n问题分布：")
        for topic, count in analyze_result["topic_distribution"].most_common():
            print(f"  - {topic}：{count}条")

        print("\n主要优化建议：")
        topics = analyze_result["topic_distribution"]
        if topics.get("物流", 0) > 2:
            print("🔸 建议优化物流发货速度")
        if topics.get("质量", 0) > 2:
            print("🔸 建议加强商品质量与品控")
        if topics.get("客服", 0) > 1:
            print("🔸 建议提升客服响应速度与态度")
        if topics.get("尺码", 0) > 1:
            print("🔸 建议优化尺码标注或版型设计")
        print("=" * 60)

# ======================
# 3. 主流程：多Agent协作调度
# ======================
def run_comment_agent_system():
    # 1. 采集
    collector = DataCollectAgent()
    comments = collector.collect()

    # 2. 清洗
    cleaner = CleanAgent()
    cleaned_comments = cleaner.clean(comments)

    # 3. 分析
    analyzer = AnalyzeAgent()
    result = analyzer.analyze(cleaned_comments)

    # 4. 报告
    reporter = ReportAgent()
    reporter.generate(result)

# ======================
# 运行系统
# ======================
if __name__ == "__main__":
    run_comment_agent_system()
