#!/usr/bin/env python3
"""
记忆系统测试套件 - Memory System Test Suite
全面测试所有模块的功能

运行:
    python3 scripts/test_memory_system.py
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from datetime import datetime


def test_config_manager():
    """测试配置管理器"""
    print("\n[测试] 配置管理器")
    
    from config_manager import ConfigManager, config, set_config
    
    # 测试获取配置
    threshold = config("autonomous.ambiguity_threshold", 3)
    assert threshold == 3, f"期望值3，实际{threshold}"
    print("  ✅ 获取配置成功")
    
    # 测试设置配置
    set_config("test.key", "value")
    assert config("test.key") == "value"
    print("  ✅ 设置配置成功")
    
    # 测试默认值
    missing = config("nonexistent.key", "default")
    assert missing == "default"
    print("  ✅ 默认值成功")
    
    print("  [通过] 配置管理器")


def test_memory_logger():
    """测试日志管理器"""
    print("\n[测试] 日志管理器")
    
    from memory_logger import get_logger, log
    
    # 测试获取日志器
    logger = get_logger("test")
    assert logger is not None
    print("  ✅ 获取日志器成功")
    
    # 测试记录日志
    logger.info("测试日志消息")
    print("  ✅ 记录日志成功")
    
    # 测试便捷函数
    log("test", "test_event", "测试详情", "info")
    print("  ✅ 便捷函数成功")
    
    print("  [通过] 日志管理器")


def test_autonomous_core():
    """测试自主意识核心"""
    print("\n[测试] 自主意识核心")
    
    from autonomous_core import ConsciousnessEngine
    
    engine = ConsciousnessEngine()
    
    # 测试关键信息提取
    result = engine.process_user_input("记住我喜欢Python")
    assert result["action"] == "notify_saved" or result["action"] == "respond"
    print("  ✅ 关键信息提取成功")
    
    # 测试模糊度检测
    result = engine.process_user_input("把这个稍微优化一下")
    assert result["action"] == "ask_clarification"
    assert len(result["questions"]) > 0
    print("  ✅ 模糊度检测成功")
    
    # 测试正常输入
    result = engine.process_user_input("你好")
    assert result["action"] in ["respond", "notify_saved"]
    print("  ✅ 正常输入处理成功")
    
    print("  [通过] 自主意识核心")


def test_satisfaction_trigger():
    """测试满意度触发器"""
    print("\n[测试] 满意度触发器")
    
    from satisfaction_trigger import SatisfactionTrigger, check_and_ask
    
    trigger = SatisfactionTrigger()
    
    # 测试任务完成触发
    result = trigger.should_ask_satisfaction("谢谢", "任务完成", task_completed=True)
    assert result["should_ask"] == True
    assert result["reason"] == "task_completed"
    print("  ✅ 任务完成触发成功")
    
    # 测试负面信号触发
    result = trigger.should_ask_satisfaction("好像不太对", "输出")
    assert result["should_ask"] == True
    assert result["reason"] == "negative_signal"
    print("  ✅ 负面信号触发成功")
    
    # 测试长时间对话触发
    trigger.conversation_round = 25
    result = trigger.should_ask_satisfaction("继续", "输出")
    assert result["should_ask"] == True
    assert result["reason"] == "long_conversation"
    print("  ✅ 长时间对话触发成功")
    
    # 测试便捷函数
    msg = check_and_ask("谢谢", "任务完成", task_completed=True)
    assert msg is not None
    assert "反馈" in msg or "满意" in msg
    print("  ✅ 便捷函数成功")
    
    print("  [通过] 满意度触发器")


def test_memory_controller():
    """测试记忆控制器"""
    print("\n[测试] 记忆控制器")
    
    from memory_controller import MemoryController, get_controller
    
    # 测试单例
    c1 = get_controller()
    c2 = get_controller()
    assert c1 is c2
    print("  ✅ 单例模式成功")
    
    # 测试处理输入
    result = c1.process_input("记住我喜欢Python")
    assert "response" in result
    assert "action_required" in result
    print("  ✅ 处理输入成功")
    
    # 测试任务流程
    c1.start_task("test", "测试任务")
    c1.record_step("步骤1", 1.0)
    report = c1.complete_task("任务结果")
    assert isinstance(report, str)
    print("  ✅ 任务流程成功")
    
    # 测试状态获取
    status = c1.get_status()
    assert "conversation_count" in status
    assert "modules" in status
    print("  ✅ 状态获取成功")
    
    print("  [通过] 记忆控制器")


def test_nightly_review():
    """测试夜间审理"""
    print("\n[测试] 夜间审理")
    
    from nightly_review import NightlyReviewEngine
    
    engine = NightlyReviewEngine()
    
    # 测试各组件方法
    duplicates = engine._merge_duplicates()
    assert isinstance(duplicates, list)
    print("  ✅ 重复合并检查成功")
    
    promoted = engine._promote_temp_memories()
    assert isinstance(promoted, list)
    print("  ✅ 记忆升级检查成功")
    
    gaps = engine._identify_knowledge_gaps()
    assert isinstance(gaps, list)
    print("  ✅ 知识缺口检查成功")
    
    conflicts = engine._detect_conflicts()
    assert isinstance(conflicts, list)
    print("  ✅ 矛盾检测成功")
    
    suggestions = engine._generate_suggestions()
    assert isinstance(suggestions, list)
    print("  ✅ 建议生成成功")
    
    print("  [通过] 夜间审理")


def test_self_review():
    """测试自我复盘"""
    print("\n[测试] 自我复盘")
    
    from self_review import SelfReviewEngine
    
    engine = SelfReviewEngine()
    
    # 测试任务流程
    engine.start_task("code", "实现测试功能")
    engine.record_step("设计", 5.0)
    engine.record_step("编码", 30.0)
    
    result = "测试代码结果" * 100  # 制造足够长的结果
    review = engine.review_task(result, "positive")
    
    assert "timestamp" in review
    assert "self_assessment" in review
    assert "issues" in review
    assert "improvements" in review
    print("  ✅ 复盘流程成功")
    
    report = engine.format_review_report(review)
    assert isinstance(report, str)
    assert len(report) > 0
    print("  ✅ 报告生成成功")
    
    print("  [通过] 自我复盘")


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("🧠 记忆系统测试套件")
    print("=" * 60)
    
    tests = [
        test_config_manager,
        test_memory_logger,
        test_autonomous_core,
        test_satisfaction_trigger,
        test_memory_controller,
        test_nightly_review,
        test_self_review,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"  ❌ [失败] {e}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"测试结果: {passed} 通过, {failed} 失败")
    print("=" * 60)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
