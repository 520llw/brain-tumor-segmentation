#!/usr/bin/env python3
"""
完全自主智能核心 - Autonomous Intelligence Core v3.0
实时运行，主动感知、自主决策、智能交互

集成:
- 模糊度检测器
- 关键信息自动提取
- 智能询问策略
- 实时记忆更新
"""

import re
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Tuple

# 配置
WORKSPACE = Path.home() / "projects/brain-tumor-segmentation"
MEMORY_DIR = WORKSPACE / "memory"
LOG_FILE = MEMORY_DIR / "ai_consciousness.log"


class ConsciousnessEngine:
    """
    自主意识引擎
    持续监控对话，主动感知需求
    """
    
    def __init__(self):
        self.conversation_history = []
        self.ambiguity_count = 0  # 连续模糊计数
        self.key_info_buffer = []  # 待确认关键信息
        
        # 强信号词（直接保存，无需确认）
        self.STRONG_SIGNALS = [
            (r'记住[：:](.+?)(?=\n|$|。|！)',
             lambda m: {"type": "preference", "content": m.group(1).strip()}),
            (r'以后|下次|以后每次(.+?)(?=\n|$|。|！)',
             lambda m: {"type": "future_rule", "content": "以后" + m.group(1).strip()}),
            (r'我(是|喜欢|偏好|讨厌|不用|总是|从不)(.+?)(?=\n|$|。|！)',
             lambda m: {"type": "user_trait", "content": m.group(0)}),
            (r'重要|关键|必须|一定(.+?)(?=\n|$|。|！)',
             lambda m: {"type": "important", "content": m.group(0)}),
        ]
        
        # 模糊度模式
        self.AMBIGUITY_PATTERNS = {
            "degree": {
                "patterns": [r'稍微|有点|比较|尽量', r'看看|试试|弄一下|搞一下'],
                "question": "你希望的'{word}'具体到什么程度？"
            },
            "reference": {
                "patterns": [r'这个|那个|它'],
                "question": "你提到的'{word}'具体指什么？"
            },
            "scope": {
                "patterns": [r'等|之类|等等', r'一些|几个'],
                "question": "除了提到的，还有其他需要包含的吗？"
            },
            "time": {
                "patterns": [r'最近|马上|尽快', r'之后|然后'],
                "question": "具体是什么时候？"
            }
        }
    
    def process_user_input(self, user_input: str) -> Dict:
        """
        处理用户输入，返回行动建议
        
        Returns:
            {
                "action": "respond" | "ask_clarification" | "notify_saved",
                "response": str,
                "saved_info": list,
                "questions": list
            }
        """
        result = {
            "action": "respond",
            "response": "",
            "saved_info": [],
            "questions": []
        }
        
        # 1. 检测并提取关键信息
        key_infos = self._extract_key_info(user_input)
        if key_infos:
            for info in key_infos:
                if info["confidence"] == "high":
                    self._save_immediately(info)
                    result["saved_info"].append(info)
                else:
                    self.key_info_buffer.append(info)
        
        # 2. 检测模糊度
        ambiguities = self._detect_ambiguity(user_input)
        if ambiguities and self._should_ask(ambiguities):
            result["action"] = "ask_clarification"
            result["questions"] = [a["question"] for a in ambiguities[:2]]
            self.ambiguity_count = 0  # 重置计数
        else:
            self.ambiguity_count += len(ambiguities)
        
        # 3. 如果有自动保存的信息，切换为通知模式
        if result["saved_info"] and result["action"] == "respond":
            result["action"] = "notify_saved"
        
        # 4. 记录到历史
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "input": user_input,
            "extracted_info": key_infos,
            "ambiguities": ambiguities
        })
        
        return result
    
    def _extract_key_info(self, text: str) -> List[Dict]:
        """提取关键信息"""
        infos = []
        
        for pattern, extractor in self.STRONG_SIGNALS:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                info = extractor(match)
                info["confidence"] = "high"
                info["source"] = text[match.start():match.end()]
                infos.append(info)
        
        return infos
    
    def _save_immediately(self, info: Dict):
        """立即保存到长期记忆"""
        memory_file = MEMORY_DIR / "MEMORY.md"
        
        # 读取现有内容
        if memory_file.exists():
            content = memory_file.read_text(encoding='utf-8')
        else:
            content = "# MEMORY.md\n\n"
        
        # 检查是否已存在（避免重复）
        if info["content"] in content:
            return
        
        # 追加到自动记录区
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        new_entry = f"\n### 自动记录 {timestamp}\n- **{info['type']}**: {info['content']}\n"
        
        # 找到"自动记录区"或添加到末尾
        if "## 自动记录区" in content:
            parts = content.split("## 自动记录区")
            content = parts[0] + "## 自动记录区" + new_entry + parts[1]
        else:
            content += "\n## 自动记录区\n" + new_entry
        
        # 写回
        memory_file.write_text(content, encoding='utf-8')
        
        # 记录日志
        self._log(f"自动保存: {info['content'][:50]}")
    
    def _detect_ambiguity(self, text: str) -> List[Dict]:
        """检测模糊度"""
        ambiguities = []
        
        for amb_type, config in self.AMBIGUITY_PATTERNS.items():
            for pattern in config["patterns"]:
                matches = re.finditer(pattern, text)
                for match in matches:
                    word = match.group()
                    question = config["question"].format(word=word)
                    ambiguities.append({
                        "type": amb_type,
                        "word": word,
                        "question": question,
                        "context": text[max(0, match.start()-20):min(len(text), match.end()+20)]
                    })
        
        return ambiguities
    
    def _should_ask(self, ambiguities: List[Dict]) -> bool:
        """判断是否应该询问"""
        # 关键任务必须澄清
        critical_types = ["scope", "expectation"]
        if any(a["type"] in critical_types for a in ambiguities):
            return True
        
        # 连续3次模糊必须澄清
        if self.ambiguity_count >= 3:
            return True
        
        # 多处模糊
        if len(ambiguities) >= 2:
            return True
        
        return False
    
    def _log(self, message: str):
        """记录日志"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(log_entry)
    
    def format_response(self, result: Dict) -> str:
        """格式化响应"""
        if result["action"] == "ask_clarification":
            response = "🤔 我注意到你的表述有些模糊，为了更好帮助你:\n\n"
            for i, q in enumerate(result["questions"], 1):
                response += f"{i}. {q}\n"
            response += "\n你可以选择回答，或者我先按理解执行？"
            return response
        
        elif result["action"] == "notify_saved":
            response = "📝 我已自动记录以下信息:\n"
            for info in result["saved_info"]:
                response += f"   • {info['content'][:80]}\n"
            response += "\n（会自动应用到未来对话）"
            return response
        
        else:
            return ""  # 正常响应，不添加额外内容


# 全局实例
consciousness = ConsciousnessEngine()


def process_input(user_input: str) -> Tuple[str, bool]:
    """
    处理用户输入的便捷函数
    
    Returns:
        (附加响应, 是否阻断正常回复)
    """
    result = consciousness.process_user_input(user_input)
    
    if result["action"] in ["ask_clarification", "notify_saved"]:
        return consciousness.format_response(result), True
    
    return "", False


if __name__ == "__main__":
    # 测试
    test_inputs = [
        "记住我不喜欢长回复",
        "把这个稍微优化一下",
        "帮我做个东西",
        "我喜欢Python",
    ]
    
    for inp in test_inputs:
        print(f"\n输入: {inp}")
        result = consciousness.process_user_input(inp)
        print(f"行动: {result['action']}")
        if result['saved_info']:
            print(f"保存: {result['saved_info']}")
        if result['questions']:
            print(f"问题: {result['questions']}")
