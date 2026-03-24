#!/usr/bin/env python3
"""
满意度自动触发器 - Satisfaction Auto-Trigger
在满足条件时自动询问用户满意度

触发条件:
1. 重要任务完成后
2. 长时间对话（20轮+）
3. 用户修改了我的输出
4. 检测到负面信号
5. 周期性检查（30分钟）
"""

import time
import re
from datetime import datetime
from typing import Optional, Dict


class SatisfactionTrigger:
    """满意度自动触发器"""
    
    def __init__(self):
        self.conversation_round = 0
        self.last_check_time = time.time()
        self.last_task_time = None
        self.asked_in_this_session = False
        
        # 触发阈值配置
        self.LONG_CONVERSATION_THRESHOLD = 20  # 20轮后询问
        self.PERIODIC_CHECK_INTERVAL = 1800    # 30分钟检查一次
        self.TASK_COMPLETE_COOLDOWN = 300      # 任务完成后5分钟内不重复询问
    
    def should_ask_satisfaction(self, 
                                user_input: str,
                                ai_output: str,
                                task_completed: bool = False) -> Dict:
        """
        判断是否应该询问满意度
        
        Returns:
            {
                "should_ask": bool,
                "reason": str,
                "message": str
            }
        """
        result = {
            "should_ask": False,
            "reason": "",
            "message": ""
        }
        
        # 条件1: 重要任务刚完成
        if task_completed:
            time_since_last = time.time() - (self.last_task_time or 0)
            if time_since_last > self.TASK_COMPLETE_COOLDOWN:
                result["should_ask"] = True
                result["reason"] = "task_completed"
                result["message"] = "任务完成！效果反馈如何？"
                self.last_task_time = time.time()
                return result
        
        # 条件2: 长时间对话
        self.conversation_round += 1
        if self.conversation_round >= self.LONG_CONVERSATION_THRESHOLD:
            if not self.asked_in_this_session:
                result["should_ask"] = True
                result["reason"] = "long_conversation"
                result["message"] = f"我们已经讨论了{self.conversation_round}轮，效果怎么样？"
                self.asked_in_this_session = True
                return result
        
        # 条件3: 检测到负面信号
        negative_signals = [
            r'不太对', r'好像有问题', r'不对', r'错了', 
            r'不行', r'不好', r'没用', r'没理解',
            r'不是我要的', r'偏离了', r'跑题了'
        ]
        for signal in negative_signals:
            if re.search(signal, user_input):
                result["should_ask"] = True
                result["reason"] = "negative_signal"
                result["message"] = "检测到你可能有疑问，具体哪里不满意？"
                return result
        
        # 条件4: 周期性检查
        time_since_last_check = time.time() - self.last_check_time
        if time_since_last_check > self.PERIODIC_CHECK_INTERVAL:
            if self.conversation_round > 5:  # 至少对话5轮才问
                result["should_ask"] = True
                result["reason"] = "periodic_check"
                result["message"] = "过去一段时间的合作，感觉如何？"
                self.last_check_time = time.time()
                return result
        
        return result
    
    def get_feedback_options(self, reason: str) -> list:
        """根据原因返回合适的反馈选项"""
        options_map = {
            "task_completed": ["👍 满意", "👎 不满意", "💡 有建议"],
            "long_conversation": ["继续深入", "换个方向", "很满意"],
            "negative_signal": ["解释问题", "重新生成", "人工介入"],
            "periodic_check": ["很好", "一般", "需要调整"]
        }
        return options_map.get(reason, ["满意", "一般", "不满意"])
    
    def record_feedback(self, feedback: str, context: str = ""):
        """记录用户反馈"""
        from feedback_collector import record_feedback
        
        # 映射表情符号到标准反馈
        feedback_map = {
            "👍": "positive",
            "满意": "positive",
            "很好": "positive",
            
            "👎": "negative",
            "不满意": "negative",
            "需要调整": "negative",
            
            "💡": "neutral",
            "一般": "neutral"
        }
        
        standardized_feedback = feedback_map.get(feedback, "neutral")
        
        record_feedback(
            task=context or "general",
            model="self",
            feedback=standardized_feedback,
            note=f"Auto-triggered feedback: {feedback}"
        )
    
    def check_and_ask(self, user_input: str, ai_output: str, task_completed: bool = False) -> str:
        """
        检查并返回满意度询问消息（类方法版本）
        
        Returns:
            询问消息 或 空字符串
        """
        result = self.should_ask_satisfaction(user_input, ai_output, task_completed)
        
        if result["should_ask"]:
            options = self.get_feedback_options(result["reason"])
            message = result["message"] + "\n"
            message += " ".join([f"[{opt}]" for opt in options])
            return message
        
        return ""


# 全局实例
trigger = SatisfactionTrigger()


def check_and_ask(user_input: str, ai_output: str, task_completed: bool = False) -> Optional[str]:
    """
    便捷函数：检查是否应该询问满意度
    
    Returns:
        询问消息 或 None
    """
    # 使用全局 trigger 实例
    result = trigger.should_ask_satisfaction(user_input, ai_output, task_completed)
    
    if result["should_ask"]:
        options = trigger.get_feedback_options(result["reason"])
        message = result["message"] + "\n"
        message += " ".join([f"[{opt}]" for opt in options])
        return message
    
    return None


if __name__ == "__main__":
    # 测试
    print("测试满意度触发器...")
    
    # 测试1: 任务完成
    result = trigger.should_ask_satisfaction("谢谢", "任务完成", task_completed=True)
    print(f"任务完成: {result}")
    
    # 测试2: 负面信号
    result = trigger.should_ask_satisfaction("好像不太对", "输出...")
    print(f"负面信号: {result}")
    
    # 测试3: 长时间对话
    trigger.conversation_round = 25
    result = trigger.should_ask_satisfaction("继续", "输出...")
    print(f"长时间对话: {result}")
