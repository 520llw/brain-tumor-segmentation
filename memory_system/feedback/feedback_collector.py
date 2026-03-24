#!/usr/bin/env python3
"""
反馈收集系统
记录每次任务的成功/失败案例，形成案例库

使用方法:
    from scripts.feedback_collector import record_feedback, get_similar_cases
    
    # 记录反馈
    record_feedback(
        task="设计网络架构",
        model="opus",
        feedback="positive",
        note="级联解码器设计很好"
    )
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional

WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
FEEDBACK_FILE = WORKSPACE / "memory/feedback.json"
CASES_DIR = WORKSPACE / "memory/cases"


def ensure_dirs():
    """确保目录存在"""
    CASES_DIR.mkdir(parents=True, exist_ok=True)


def record_feedback(
    task: str,
    model: str,
    feedback: str,  # "positive", "negative", "neutral"
    note: str = "",
    category: str = "general"  # "architecture", "code", "writing", "general"
) -> dict:
    """
    记录任务反馈
    
    Args:
        task: 任务描述
        model: 使用的模型
        feedback: positive/negative/neutral
        note: 详细说明
        category: 任务类别
    
    Returns:
        记录的字典
    """
    ensure_dirs()
    
    record = {
        "timestamp": datetime.now().isoformat(),
        "task": task,
        "model": model,
        "feedback": feedback,
        "note": note,
        "category": category,
        "score": 1.0 if feedback == "positive" else (-1.0 if feedback == "negative" else 0.0)
    }
    
    # 读取现有反馈
    if FEEDBACK_FILE.exists():
        with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = {"records": [], "stats": {}}
    
    # 添加新记录
    data["records"].append(record)
    
    # 更新统计
    if category not in data["stats"]:
        data["stats"][category] = {"positive": 0, "negative": 0, "neutral": 0}
    data["stats"][category][feedback] += 1
    
    # 保存
    with open(FEEDBACK_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    # 如果是成功案例，保存到案例库
    if feedback == "positive":
        save_success_case(record)
    
    print(f"✅ 已记录反馈: {task} ({feedback})")
    return record


def save_success_case(record: dict):
    """保存成功案例"""
    ensure_dirs()
    
    case_id = datetime.now().strftime("%Y%m%d%H%M%S")
    case_file = CASES_DIR / f"success_{case_id}.json"
    
    with open(case_file, 'w', encoding='utf-8') as f:
        json.dump(record, f, ensure_ascii=False, indent=2)


def get_feedback_stats() -> dict:
    """获取反馈统计"""
    if not FEEDBACK_FILE.exists():
        return {"total": 0, "stats": {}}
    
    with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    total = len(data["records"])
    positive = sum(1 for r in data["records"] if r["feedback"] == "positive")
    negative = sum(1 for r in data["records"] if r["feedback"] == "negative")
    
    return {
        "total": total,
        "positive": positive,
        "negative": negative,
        "neutral": total - positive - negative,
        "satisfaction_rate": positive / total if total > 0 else 0,
        "by_category": data.get("stats", {})
    }


def get_similar_cases(task_keywords: List[str], category: str = None, top_k: int = 3) -> List[dict]:
    """
    检索相似案例
    
    Args:
        task_keywords: 任务关键词列表
        category: 可选的类别过滤
        top_k: 返回前k个
    
    Returns:
        相似案例列表
    """
    if not FEEDBACK_FILE.exists():
        return []
    
    with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 简单匹配（未来可以用向量相似度）
    scored_cases = []
    for record in data["records"]:
        if category and record.get("category") != category:
            continue
        
        # 计算匹配分数
        score = 0
        task_lower = record["task"].lower()
        for keyword in task_keywords:
            if keyword.lower() in task_lower:
                score += 1
        
        # 加上反馈分数权重
        score += record.get("score", 0) * 0.5
        
        scored_cases.append((score, record))
    
    # 排序并返回前k个
    scored_cases.sort(key=lambda x: x[0], reverse=True)
    return [case for score, case in scored_cases[:top_k]]


def suggest_improvements(category: str) -> List[str]:
    """
    基于历史反馈给出改进建议
    
    Args:
        category: 任务类别
    
    Returns:
        改进建议列表
    """
    suggestions = []
    
    stats = get_feedback_stats()
    cat_stats = stats.get("by_category", {}).get(category, {})
    
    if cat_stats.get("negative", 0) > cat_stats.get("positive", 0):
        suggestions.append(f"{category} 类任务负面反馈较多，建议调整策略")
    
    # 读取具体反馈
    if FEEDBACK_FILE.exists():
        with open(FEEDBACK_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        negative_notes = [
            r["note"] for r in data["records"]
            if r.get("category") == category and r["feedback"] == "negative" and r["note"]
        ]
        
        if negative_notes:
            suggestions.append(f"历史问题: {negative_notes[-1]}")  # 最近的问题
    
    return suggestions


def print_feedback_report():
    """打印反馈报告"""
    stats = get_feedback_stats()
    
    print("=" * 50)
    print("📊 反馈统计报告")
    print("=" * 50)
    print()
    print(f"总记录数: {stats['total']}")
    print(f"👍 正面: {stats['positive']}")
    print(f"👎 负面: {stats['negative']}")
    print(f"😐 中性: {stats['neutral']}")
    print(f"满意度: {stats['satisfaction_rate']*100:.1f}%")
    print()
    
    if stats["by_category"]:
        print("按类别统计:")
        for cat, counts in stats["by_category"].items():
            total = counts["positive"] + counts["negative"] + counts["neutral"]
            rate = counts["positive"] / total if total > 0 else 0
            print(f"  {cat}: {rate*100:.0f}% 满意度")
    
    print()
    print("=" * 50)


if __name__ == "__main__":
    # 测试
    print_feedback_report()
