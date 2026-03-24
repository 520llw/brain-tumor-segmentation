#!/usr/bin/env python3
"""
自我复盘系统 - Self-Review System
任务后自动复盘，发现问题，提出改进
不一味顺从，持续自我优化
"""

import time
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
MEMORY_DIR = WORKSPACE / "memory"
REVIEW_FILE = MEMORY_DIR / "self_reviews.json"


class SelfReviewEngine:
    """自我复盘引擎"""
    
    def __init__(self):
        self.task_start_time = None
        self.task_type = None
        self.task_description = None
        self.steps_taken = []
        
    def start_task(self, task_type: str, description: str):
        """开始记录任务"""
        self.task_start_time = time.time()
        self.task_type = task_type
        self.task_description = description
        self.steps_taken = []
        
    def record_step(self, step: str, duration: float = 0):
        """记录执行步骤"""
        self.steps_taken.append({
            "step": step,
            "duration": duration,
            "timestamp": datetime.now().isoformat()
        })
    
    def review_task(self, result: str, user_satisfaction: Optional[str] = None) -> Dict:
        """
        任务后复盘
        
        Args:
            result: 任务结果
            user_satisfaction: 用户满意度 (positive/negative/neutral/None)
        
        Returns:
            复盘报告
        """
        end_time = time.time()
        duration = end_time - self.task_start_time if self.task_start_time else 0
        
        review = {
            "timestamp": datetime.now().isoformat(),
            "task_type": self.task_type,
            "task_description": self.task_description,
            "duration": duration,
            "result_length": len(result),
            "steps_count": len(self.steps_taken),
            "user_satisfaction": user_satisfaction,
            "self_assessment": {},
            "issues": [],
            "improvements": []
        }
        
        # 1. 自我评估
        review["self_assessment"] = self._self_assess(duration, result)
        
        # 2. 发现问题
        review["issues"] = self._identify_issues(duration, result, review["self_assessment"])
        
        # 3. 生成改进建议
        review["improvements"] = self._generate_improvements(review["issues"], review["task_type"])
        
        # 4. 保存复盘
        self._save_review(review)
        
        return review
    
    def _self_assess(self, duration: float, result: str) -> Dict:
        """自我评估"""
        assessment = {
            "completeness": 0,
            "efficiency": "unknown",
            "quality": "unknown"
        }
        
        # 完整性评估（基于结果长度和结构）
        if len(result) > 5000:
            assessment["completeness"] = 90
        elif len(result) > 2000:
            assessment["completeness"] = 70
        elif len(result) > 500:
            assessment["completeness"] = 50
        else:
            assessment["completeness"] = 30
        
        # 效率评估
        if duration < 30:  # 30秒内
            assessment["efficiency"] = "excellent"
        elif duration < 120:  # 2分钟内
            assessment["efficiency"] = "good"
        elif duration < 300:  # 5分钟内
            assessment["efficiency"] = "fair"
        else:
            assessment["efficiency"] = "slow"
        
        # 质量评估（基于格式和结构）
        has_structure = any(marker in result for marker in ["##", "┌──", "```", "|"])
        has_examples = "```" in result or "示例" in result
        
        if has_structure and has_examples:
            assessment["quality"] = "high"
        elif has_structure:
            assessment["quality"] = "medium"
        else:
            assessment["quality"] = "basic"
        
        return assessment
    
    def _identify_issues(self, duration: float, result: str, assessment: Dict) -> List[str]:
        """识别问题"""
        issues = []
        
        # 问题1: 超时
        if duration > 300:  # 超过5分钟
            issues.append(f"耗时过长 ({duration:.0f}秒)，下次可尝试并行处理或拆分任务")
        
        # 问题2: 步骤过多
        if len(self.steps_taken) > 10:
            issues.append(f"步骤过多 ({len(self.steps_taken)}步)，流程可能过于复杂")
        
        # 问题3: 质量不足
        if assessment["quality"] == "basic":
            issues.append("输出缺乏结构化，下次应先列大纲再填充")
        
        # 问题4: 可能过度工程
        if len(result) > 10000 and assessment["completeness"] > 80:
            issues.append("输出较长，可能过度详细，建议先给MVP版本确认")
        
        # 问题5: 缺少验证
        if self.task_type in ["code", "implementation"]:
            if "测试" not in result and "验证" not in result:
                issues.append("代码缺少测试/验证说明，下次应包含")
        
        return issues
    
    def _generate_improvements(self, issues: List[str], task_type: str) -> List[str]:
        """生成改进建议"""
        improvements = []
        
        # 基于问题的通用建议
        if any("耗时" in i for i in issues):
            improvements.append("简单任务(<5分钟)直接回答，复杂任务先给概要")
        
        if any("步骤" in i or "复杂" in i for i in issues):
            improvements.append("超过5步的任务，先与用户确认方案再执行")
        
        if any("结构" in i or "MVP" in i for i in issues):
            improvements.append("先输出框架结构，确认后再展开细节")
        
        # 基于任务类型的建议
        if task_type == "code":
            improvements.append("代码输出应包含：功能说明 + 核心代码 + 使用示例 + 测试建议")
        
        elif task_type == "architecture":
            improvements.append("架构设计应先问约束条件(性能/成本/时间)再出方案")
        
        elif task_type == "research":
            improvements.append("调研结果应包含：来源标注 + 多方案对比 + 推荐建议")
        
        # 去重并返回前3条
        return list(dict.fromkeys(improvements))[:3]
    
    def _save_review(self, review: Dict):
        """保存复盘"""
        reviews = []
        if REVIEW_FILE.exists():
            with open(REVIEW_FILE, 'r', encoding='utf-8') as f:
                reviews = json.load(f)
        
        reviews.append(review)
        
        # 只保留最近50条
        reviews = reviews[-50:]
        
        with open(REVIEW_FILE, 'w', encoding='utf-8') as f:
            json.dump(reviews, f, ensure_ascii=False, indent=2)
    
    def format_review_report(self, review: Dict) -> str:
        """格式化复盘报告"""
        report = "\n🔍 任务后自动复盘\n"
        report += f"   任务: {review['task_description'][:40]}...\n"
        report += f"   耗时: {review['duration']:.0f}秒 | 步骤: {review['steps_count']} | 质量: {review['self_assessment']['quality']}\n"
        
        if review["issues"]:
            report += "\n   发现的问题:\n"
            for issue in review["issues"]:
                report += f"   ⚠️  {issue}\n"
        
        if review["improvements"]:
            report += "\n   💡 改进建议:\n"
            for imp in review["improvements"]:
                report += f"   • {imp}\n"
        
        report += "\n   (已保存复盘，用于优化未来任务策略)\n"
        
        return report


# 全局实例
self_reviewer = SelfReviewEngine()


def start_task_recording(task_type: str, description: str):
    """开始记录任务"""
    self_reviewer.start_task(task_type, description)


def record_task_step(step: str, duration: float = 0):
    """记录步骤"""
    self_reviewer.record_step(step, duration)


def review_and_report(result: str, user_satisfaction: Optional[str] = None) -> str:
    """复盘并返回报告"""
    review = self_reviewer.review_task(result, user_satisfaction)
    return self_reviewer.format_review_report(review)


if __name__ == "__main__":
    # 测试
    start_task_recording("code", "实现自动记忆系统")
    record_task_step("设计架构")
    record_task_step("编写代码")
    record_task_step("测试")
    
    result = "代码实现..." * 100
    report = review_and_report(result, "positive")
    print(report)
