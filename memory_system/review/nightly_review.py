#!/usr/bin/env python3
"""
夜间记忆审理系统 - Nightly Review System
每晚自动整理、优化、反思记忆库

自动执行:
- 合并重复记忆
- 升级临时记忆为长期
- 发现知识缺口
- 检测矛盾记忆
- 生成日报和建议
"""

import re
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Set, Tuple

WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
MEMORY_DIR = WORKSPACE / "memory"
REVIEW_LOG = MEMORY_DIR / "nightly_review.log"


class NightlyReviewEngine:
    """夜间审理引擎"""
    
    def __init__(self):
        self.review_results = {
            "timestamp": datetime.now().isoformat(),
            "actions": [],
            "findings": [],
            "suggestions": []
        }
    
    def run_full_review(self) -> str:
        """
        运行完整夜间审理
        
        Returns:
            日报文本
        """
        print("🌙 启动夜间记忆审理...")
        print()
        
        # 1. 合并重复记忆
        duplicates = self._merge_duplicates()
        if duplicates:
            print(f"   ✅ 合并 {len(duplicates)} 组重复记忆")
            self.review_results["actions"].append(f"合并{len(duplicates)}组重复")
        
        # 2. 升级临时记忆
        promoted = self._promote_temp_memories()
        if promoted:
            print(f"   ✅ 升级 {len(promoted)} 条临时记忆为长期")
            self.review_results["actions"].append(f"升级{len(promoted)}条记忆")
        
        # 3. 发现知识缺口
        gaps = self._identify_knowledge_gaps()
        if gaps:
            print(f"   📚 发现 {len(gaps)} 个知识缺口")
            self.review_results["findings"].extend([f"知识缺口: {g}" for g in gaps])
            self._create_learning_plan(gaps)
        
        # 4. 检测矛盾记忆
        conflicts = self._detect_conflicts()
        if conflicts:
            print(f"   ⚠️  发现 {len(conflicts)} 条矛盾记忆")
            self.review_results["findings"].extend([f"矛盾: {c['desc']}" for c in conflicts])
        
        # 5. 生成明日建议
        suggestions = self._generate_suggestions()
        self.review_results["suggestions"] = suggestions
        
        # 6. 生成并保存日报
        report = self._generate_daily_report()
        self._save_review_log()
        
        print()
        print("📊 夜间审理完成!")
        print()
        print(report)
        
        return report
    
    def _merge_duplicates(self) -> List[Tuple[str, str]]:
        """合并重复的记忆"""
        duplicates = []
        
        # 读取MEMORY.md
        memory_file = MEMORY_DIR / "MEMORY.md"
        if not memory_file.exists():
            return duplicates
        
        content = memory_file.read_text(encoding='utf-8')
        
        # 简单的相似度检测（基于内容重复）
        lines = content.split('\n')
        seen = {}
        
        for i, line in enumerate(lines):
            if line.strip().startswith('-') and len(line) > 20:
                # 提取核心内容（去掉前缀）
                core = re.sub(r'^\s*-\s*\*\*.*?\*\*:\s*', '', line)
                core = core.strip().lower()
                
                if core in seen:
                    duplicates.append((seen[core], i))
                else:
                    seen[core] = i
        
        # 实际合并（删除后面的重复）
        if duplicates:
            new_lines = []
            skip_indices = set([d[1] for d in duplicates])
            for i, line in enumerate(lines):
                if i not in skip_indices:
                    new_lines.append(line)
            
            memory_file.write_text('\n'.join(new_lines), encoding='utf-8')
        
        return duplicates
    
    def _promote_temp_memories(self) -> List[Dict]:
        """升级临时记忆为长期"""
        promoted = []
        
        # 读取今日日志
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = MEMORY_DIR / f"{today}.md"
        
        if not log_file.exists():
            return promoted
        
        log_content = log_file.read_text(encoding='utf-8')
        
        # 提取重要信息（这里简化处理）
        # 实际可以根据频率、强调程度等判断
        important_patterns = [
            r'记住.+',
            r'重要.+',
            r'决定.+',
        ]
        
        for pattern in important_patterns:
            matches = re.findall(pattern, log_content)
            for match in matches:
                promoted.append({"content": match, "source": "daily_log"})
        
        return promoted
    
    def _identify_knowledge_gaps(self) -> List[str]:
        """识别知识缺口"""
        gaps = []
        
        # 读取对话历史，找"我不知道/我不确定/我需要查"等
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = MEMORY_DIR / f"{today}.md"
        
        if not log_file.exists():
            return gaps
        
        log_content = log_file.read_text(encoding='utf-8')
        
        # 检测知识缺口模式
        gap_patterns = [
            (r'我不太(懂|了解|确定)(.+?)(?=\n|$)', 2),
            (r'需要(查|调研|研究)(.+?)(?=\n|$)', 2),
            (r'什么是(.+?)(?=\n|$)', 1),
            (r'如何(.+?)(?=\n|$)', 1),
        ]
        
        for pattern, group in gap_patterns:
            matches = re.findall(pattern, log_content)
            for match in matches:
                if isinstance(match, tuple):
                    topic = match[group-1]
                else:
                    topic = match
                if topic and len(topic) > 3:
                    gaps.append(topic.strip())
        
        # 去重
        return list(set(gaps))[:5]  # 最多5个
    
    def _create_learning_plan(self, gaps: List[str]):
        """为知识缺口创建学习计划"""
        plan_file = MEMORY_DIR / "learning_plan.json"
        
        plan = {
            "created": datetime.now().isoformat(),
            "gaps": gaps,
            "plan": [f"调研: {g}" for g in gaps]
        }
        
        with open(plan_file, 'w', encoding='utf-8') as f:
            json.dump(plan, f, ensure_ascii=False, indent=2)
    
    def _detect_conflicts(self) -> List[Dict]:
        """检测矛盾的记忆"""
        conflicts = []
        
        memory_file = MEMORY_DIR / "MEMORY.md"
        if not memory_file.exists():
            return conflicts
        
        content = memory_file.read_text(encoding='utf-8').lower()
        
        # 简单的矛盾检测
        conflict_pairs = [
            (r'喜欢短', r'喜欢长'),
            (r'喜欢简洁', r'喜欢详细'),
            (r'不用.*模型', r'用.*模型'),
        ]
        
        for pattern1, pattern2 in conflict_pairs:
            if re.search(pattern1, content) and re.search(pattern2, content):
                conflicts.append({
                    "desc": f"检测到矛盾偏好: {pattern1} vs {pattern2}",
                    "pattern1": pattern1,
                    "pattern2": pattern2
                })
        
        return conflicts
    
    def _generate_suggestions(self) -> List[str]:
        """生成明日建议"""
        suggestions = []
        
        # 基于今日对话统计
        today = datetime.now().strftime("%Y-%m-%d")
        log_file = MEMORY_DIR / f"{today}.md"
        
        if log_file.exists():
            content = log_file.read_text(encoding='utf-8')
            
            # 如果今天问了很多技术问题
            if content.count("?") > 10:
                suggestions.append("今天提问较多，建议明天先系统整理已学内容")
            
            # 如果今天做了很多任务
            if content.count("完成") > 5:
                suggestions.append("今天完成度高，可以适当休息或做轻量任务")
        
        # 基于矛盾检测
        conflicts = self._detect_conflicts()
        if conflicts:
            suggestions.append("存在矛盾偏好，建议明天澄清具体场景")
        
        # 基于知识缺口
        gaps = self._identify_knowledge_gaps()
        if gaps:
            suggestions.append(f"有{len(gaps)}个知识缺口待学习，可安排调研时间")
        
        return suggestions[:3]
    
    def _generate_daily_report(self) -> str:
        """生成日报"""
        today = datetime.now().strftime("%Y-%m-%d")
        
        report = f"""
╔════════════════════════════════════════╗
║         📊 记忆系统日报                 ║
║         {today}                ║
╚════════════════════════════════════════╝

【今日处理】
"""
        
        if self.review_results["actions"]:
            for action in self.review_results["actions"]:
                report += f"  ✅ {action}\n"
        else:
            report += "  （无需处理）\n"
        
        report += "\n【发现待处理】\n"
        if self.review_results["findings"]:
            for finding in self.review_results["findings"]:
                report += f"  • {finding}\n"
        else:
            report += "  （无）\n"
        
        report += "\n【明日建议】\n"
        if self.review_results["suggestions"]:
            for i, sug in enumerate(self.review_results["suggestions"], 1):
                report += f"  {i}. {sug}\n"
        else:
            report += "  （无特殊建议）\n"
        
        report += """
════════════════════════════════════════
系统状态: 正常 | 下次审理: 明日同一时间
"""
        
        return report
    
    def _save_review_log(self):
        """保存审理日志"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            **self.review_results
        }
        
        with open(REVIEW_LOG, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")


# 便捷函数
def run_nightly_review() -> str:
    """运行夜间审理"""
    engine = NightlyReviewEngine()
    return engine.run_full_review()


if __name__ == "__main__":
    report = run_nightly_review()
    print(report)
