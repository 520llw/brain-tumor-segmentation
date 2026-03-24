#!/usr/bin/env python3
"""
记忆系统管理器 v3.0 - 完全自主智能

集成:
- 实时自主意识 (autonomous_core)
- 夜间审理 (nightly_review)
- 自我复盘 (self_review)

使用方法:
    python3 scripts/memory_manager_v3.py
    
或导入使用:
    from scripts.memory_manager_v3 import consciousness, self_reviewer, run_nightly_review
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from autonomous_core import consciousness, process_input
from nightly_review import run_nightly_review
from self_review import self_reviewer, start_task_recording, record_task_step, review_and_report


def show_help():
    """显示帮助"""
    print("""
🧠 记忆系统管理器 v3.0 - 完全自主智能

用法: python3 scripts/memory_manager_v3.py <命令>

命令:
    review          运行夜间审理
    status          查看系统状态
    help            显示此帮助

导入使用:
    from scripts.memory_manager_v3 import consciousness, self_reviewer
    
    # 处理输入（自动检测模糊度、提取关键信息）
    result = consciousness.process_user_input("用户输入")
    
    # 开始任务记录（用于复盘）
    self_reviewer.start_task("code", "实现功能")
    
    # 任务后复盘
    report = review_and_report("任务结果")

功能模块:
    1. 实时自主意识
       - 模糊度检测：自动识别"稍微、这个、弄一下"等模糊词
       - 主动询问：关键模糊时主动追问澄清
       - 关键信息提取：自动识别"记住、以后、我喜欢"
       - 主动通知：保存后告知用户
    
    2. 夜间自动审理
       - 合并重复记忆
       - 升级临时记忆为长期
       - 发现知识缺口
       - 检测矛盾记忆
       - 生成日报和建议
    
    3. 自我复盘
       - 任务后自动评估
       - 发现问题（耗时、质量、步骤等）
       - 生成改进建议
       - 持续优化策略
""")


def show_status():
    """显示系统状态"""
    from pathlib import Path
    
    workspace = Path.home() / "projects/brain-tumor-segmentation"
    memory_dir = workspace / "memory"
    
    print("=" * 60)
    print("🧠 完全自主记忆系统 v3.0 - 状态")
    print("=" * 60)
    print()
    
    # 检查核心模块
    modules = {
        "实时自主意识": "autonomous_core.py",
        "夜间审理": "nightly_review.py",
        "自我复盘": "self_review.py",
    }
    
    print("【核心模块】")
    for name, file in modules.items():
        exists = (workspace / "scripts" / file).exists()
        status = "✅" if exists else "❌"
        print(f"  {status} {name}")
    
    print()
    
    # 检查记忆资产
    print("【记忆资产】")
    components = {
        "长期记忆 (MEMORY.md)": memory_dir.parent / "MEMORY.md",
        "每日日志": list(memory_dir.glob("*.md")),
        "语义摘要": list((memory_dir / "semantic").glob("*.md")) if (memory_dir / "semantic").exists() else [],
        "原子笔记": list((memory_dir / "atoms").glob("*.md")) if (memory_dir / "atoms").exists() else [],
        "成功案例": list((memory_dir / "cases").glob("*.json")) if (memory_dir / "cases").exists() else [],
        "反馈记录": memory_dir / "feedback.json",
        "自我复盘": memory_dir / "self_reviews.json",
    }
    
    for name, path in components.items():
        if isinstance(path, list):
            count = len(path)
            status = "✅" if count > 0 else "⚠️"
            print(f"  {status} {name}: {count} 条")
        else:
            exists = path.exists()
            status = "✅" if exists else "⚠️"
            print(f"  {status} {name}")
    
    print()
    print("【自主能力状态】")
    print("  🟢 模糊度检测: 运行中")
    print("  🟢 关键信息提取: 运行中")
    print("  🟢 主动询问: 运行中")
    print("  🟢 自动保存通知: 运行中")
    print("  🟡 夜间审理: 需手动触发或说'今天结束'")
    print("  🟢 自我复盘: 任务后自动运行")
    
    print()
    print("=" * 60)


def main():
    """主函数"""
    if len(sys.argv) < 2:
        show_help()
        return
    
    command = sys.argv[1].lower()
    
    if command == "review":
        run_nightly_review()
    elif command == "status":
        show_status()
    elif command in ["help", "-h", "--help"]:
        show_help()
    else:
        print(f"❌ 未知命令: {command}")
        show_help()


if __name__ == "__main__":
    main()
