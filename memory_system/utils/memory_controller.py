#!/usr/bin/env python3
"""
记忆系统主控器 - Memory System Controller
统一协调所有模块，提供完整的工作流

使用方法:
    from memory_controller import MemoryController
    
    controller = MemoryController()
    
    # 处理用户输入
    result = controller.process_input("用户输入")
    
    # 开始任务
    controller.start_task("code", "实现功能")
    
    # 完成任务
    controller.complete_task("任务结果")
    
    # 运行夜间审理
    controller.run_nightly_review()
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from typing import Dict, Optional, Tuple
from datetime import datetime

# 导入所有模块
from autonomous_core import ConsciousnessEngine
from nightly_review import NightlyReviewEngine
from self_review import SelfReviewEngine
from satisfaction_trigger import SatisfactionTrigger
from config_manager import config
from memory_logger import get_logger, log


class MemoryController:
    """
    记忆系统主控器
    统一协调所有模块的工作
    """
    
    def __init__(self):
        self.logger = get_logger("controller")
        self.logger.info("初始化记忆系统控制器")
        
        # 初始化各模块
        try:
            self.consciousness = ConsciousnessEngine()
            self.nightly = NightlyReviewEngine()
            self.self_review = SelfReviewEngine()
            self.satisfaction = SatisfactionTrigger()
            self.logger.info("所有模块初始化成功")
        except Exception as e:
            self.logger.error(f"模块初始化失败: {e}")
            raise
        
        self.current_task = None
        self.conversation_count = 0
    
    def process_input(self, user_input: str) -> Dict:
        """
        处理用户输入的主入口
        
        流程:
        1. 自主意识处理 (提取信息、检测模糊度)
        2. 满意度触发检查
        3. 返回处理结果
        
        Args:
            user_input: 用户输入文本
        
        Returns:
            {
                "response": str,  # 附加响应（询问或通知）
                "action_required": bool,  # 是否需要用户响应
                "data": dict  # 处理数据
            }
        """
        result = {
            "response": "",
            "action_required": False,
            "data": {}
        }
        
        try:
            self.logger.info(f"处理输入: {user_input[:50]}...")
            self.conversation_count += 1
            
            # 1. 自主意识处理
            conscious_result = self.consciousness.process_user_input(user_input)
            result["data"]["consciousness"] = conscious_result
            
            # 如果有自动保存的信息，添加到响应
            if conscious_result.get("action") == "notify_saved":
                saved = conscious_result.get("saved_info", [])
                if saved:
                    result["response"] += "\n📝 我已自动记录:\n"
                    for info in saved:
                        result["response"] += f"   • {info.get('content', '')[:60]}\n"
                    result["response"] += "   (会自动应用到未来对话)\n"
            
            # 如果需要询问，添加到响应
            if conscious_result.get("action") == "ask_clarification":
                questions = conscious_result.get("questions", [])
                if questions:
                    result["response"] += "\n🤔 我需要澄清:\n"
                    for i, q in enumerate(questions, 1):
                        result["response"] += f"{i}. {q}\n"
                    result["action_required"] = True
            
            # 2. 检查满意度触发
            satisfaction_msg = self.satisfaction.check_and_ask(
                user_input, 
                result.get("response", ""),
                task_completed=False
            )
            if satisfaction_msg:
                result["response"] += "\n" + satisfaction_msg
                result["action_required"] = True
            
            self.logger.info("输入处理完成")
            
        except Exception as e:
            self.logger.error(f"处理输入时出错: {e}")
            # 出错时不阻断，继续正常响应
        
        return result
    
    def start_task(self, task_type: str, description: str):
        """
        开始记录一个任务
        
        Args:
            task_type: 任务类型 (code/architecture/research/...)
            description: 任务描述
        """
        try:
            self.self_review.start_task(task_type, description)
            self.current_task = {
                "type": task_type,
                "description": description,
                "start_time": datetime.now()
            }
            self.logger.info(f"开始任务: {description[:50]}...")
        except Exception as e:
            self.logger.error(f"开始任务失败: {e}")
    
    def record_step(self, step: str, duration: float = 0):
        """记录任务步骤"""
        try:
            self.self_review.record_step(step, duration)
        except Exception as e:
            self.logger.error(f"记录步骤失败: {e}")
    
    def complete_task(self, result: str, user_feedback: Optional[str] = None) -> str:
        """
        完成任务并复盘
        
        Args:
            result: 任务结果
            user_feedback: 用户反馈 (positive/negative/neutral)
        
        Returns:
            复盘报告
        """
        try:
            self.logger.info("完成任务，开始复盘")
            
            # 自我复盘
            review = self.self_review.review_task(result, user_feedback)
            report = self.self_review.format_review_report(review)
            
            # 检查是否需要询问满意度
            if not user_feedback:
                satisfaction_msg = self.satisfaction.check_and_ask(
                    "", result, task_completed=True
                )
                if satisfaction_msg:
                    report += "\n" + satisfaction_msg
            
            self.current_task = None
            self.logger.info("任务复盘完成")
            
            return report
            
        except Exception as e:
            self.logger.error(f"任务复盘失败: {e}")
            return ""
    
    def run_nightly_review(self) -> str:
        """
        运行夜间审理
        
        Returns:
            审理日报
        """
        try:
            self.logger.info("启动夜间审理")
            report = self.nightly.run_full_review()
            self.logger.info("夜间审理完成")
            return report
        except Exception as e:
            self.logger.error(f"夜间审理失败: {e}")
            return f"夜间审理出错: {e}"
    
    def record_feedback(self, feedback: str, context: str = ""):
        """记录用户反馈"""
        try:
            self.satisfaction.record_feedback(feedback, context)
            self.logger.info(f"记录反馈: {feedback}")
        except Exception as e:
            self.logger.error(f"记录反馈失败: {e}")
    
    def get_status(self) -> Dict:
        """获取系统状态"""
        return {
            "conversation_count": self.conversation_count,
            "current_task": self.current_task,
            "modules": {
                "consciousness": self.consciousness is not None,
                "nightly": self.nightly is not None,
                "self_review": self.self_review is not None,
                "satisfaction": self.satisfaction is not None
            }
        }


# 全局实例
_controller = None


def get_controller() -> MemoryController:
    """获取控制器实例（单例）"""
    global _controller
    if _controller is None:
        _controller = MemoryController()
    return _controller


# 便捷函数
def process_input(user_input: str) -> Dict:
    """处理输入的便捷函数"""
    return get_controller().process_input(user_input)


def start_task(task_type: str, description: str):
    """开始任务的便捷函数"""
    get_controller().start_task(task_type, description)


def complete_task(result: str, feedback: Optional[str] = None) -> str:
    """完成任务的便捷函数"""
    return get_controller().complete_task(result, feedback)


def run_nightly_review() -> str:
    """夜间审理的便捷函数"""
    return get_controller().run_nightly_review()


if __name__ == "__main__":
    # 测试
    print("=== 记忆系统控制器测试 ===")
    
    controller = get_controller()
    
    # 测试处理输入
    result = controller.process_input("记住我喜欢Python")
    print(f"\n处理结果: {result}")
    
    # 测试任务流程
    controller.start_task("code", "实现测试功能")
    controller.record_step("设计架构", 5.0)
    controller.record_step("编写代码", 30.0)
    report = controller.complete_task("代码已完成")
    print(f"\n任务复盘:\n{report}")
    
    # 查看状态
    status = controller.get_status()
    print(f"\n系统状态: {status}")
