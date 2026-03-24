# 🧠 完全自主记忆系统 v3.1

一个为AI助手设计的**自主记忆管理系统**，实现真正的"记住-理解-优化"闭环。

## ✨ 核心特性

### 🎯 五大自主能力

| 能力 | 说明 | 效果 |
|:---|:---|:---|
| **模糊度检测** | 自动识别模糊指令，主动询问澄清 | 避免误解，一次做对 |
| **关键信息提取** | 从对话中提取重要信息并保存 | 自动构建用户画像 |
| **满意度触发** | 任务完成后自动询问反馈 | 持续自我优化 |
| **夜间审理** | 每日自动整理记忆库 | 去重、升级、发现知识缺口 |
| **自我复盘** | 任务后自动评估和改进 | 策略迭代优化 |

## 📦 安装

```bash
git clone https://github.com/yourusername/brain-tumor-segmentation.git
cd brain-tumor-segmentation

# 安装依赖（可选）
pip install -r requirements.txt
```

## 🚀 快速开始

### 方式1：简单使用

```python
from memory_system.utils import process_input, start_task, complete_task

# 处理用户输入（自动提取关键信息）
result = process_input("记住我喜欢Python")

# 开始任务
start_task("code", "实现功能X")

# 完成任务（自动触发满意度询问）
report = complete_task("任务完成")
```

### 方式2：完整控制

```python
from memory_system.utils import MemoryController

controller = MemoryController()

# 配置调整
from memory_system.utils import set_config
set_config("autonomous.notification_enabled", False)

# 查看状态
status = controller.get_status()
```

## 📁 项目结构

```
memory_system/
├── core/                      # 核心引擎
│   ├── autonomous_core.py    # 自主意识引擎（模糊检测、信息提取）
│   └── __init__.py
├── review/                    # 复盘系统
│   ├── nightly_review.py     # 夜间审理引擎
│   ├── self_review.py        # 自我复盘引擎
│   └── __init__.py
├── feedback/                  # 反馈系统
│   ├── satisfaction_trigger.py  # 满意度触发器
│   ├── feedback_collector.py    # 反馈收集器
│   └── __init__.py
├── utils/                     # 工具模块
│   ├── memory_controller.py  # 系统主控器
│   ├── config_manager.py     # 配置管理
│   ├── memory_logger.py      # 日志管理
│   └── __init__.py
└── tests/
    └── test_memory_system.py # 完整测试套件
```

## 🎮 使用示例

### 场景1：日常对话记忆

```python
# 用户说
user_input = "记住我喜欢Python，以后代码都用Python写"

# 系统自动
result = process_input(user_input)
# 输出: 📝 我已自动记录: 我喜欢Python

# 保存到: MEMORY.md
# 以后对话自动应用此偏好
```

### 场景2：任务执行与复盘

```python
# 开始任务
start_task("architecture", "设计网络架构")

# 记录步骤
record_step("调研方案", 10.0)
record_step("绘制架构图", 20.0)
record_step("编写文档", 15.0)

# 完成任务
report = complete_task("架构设计完成")
# 输出:
# 🔍 任务后自动复盘
#    任务: 设计网络架构
#    耗时: 45分钟 | 步骤: 3 | 质量: excellent
#    发现的问题: 无
#    
# 任务完成！效果反馈如何？
# [👍 满意] [👎 不满意] [💡 有建议]
```

### 场景3：夜间审理

```python
# 用户说"今天结束"或手动调用
from memory_system.review import NightlyReviewEngine

engine = NightlyReviewEngine()
report = engine.run_full_review()

# 自动完成:
# - 合并重复记忆
# - 升级临时记忆到长期
# - 发现知识缺口
# - 生成学习建议
```

## ⚙️ 配置

配置文件位置: `config/memory_config.json`

```json
{
    "autonomous": {
        "ambiguity_threshold": 3,
        "auto_save_enabled": true
    },
    "satisfaction": {
        "long_conversation_threshold": 20,
        "task_cooldown": 300
    },
    "nightly_review": {
        "auto_trigger": true,
        "merge_duplicates": true
    }
}
```

## 🧪 测试

```bash
# 运行完整测试
python3 memory_system/tests/test_memory_system.py

# 预期输出: 7个模块全部通过 ✅
```

## 🔄 工作流

```
用户输入
    ↓
[自主意识引擎] → 提取信息 + 检测模糊度
    ↓
[满意度触发器] → 检查是否需要询问满意度
    ↓
生成回复
    ↓
[反馈收集] → 记录用户反馈
    ↓
[自我复盘] → 任务后评估和改进
    ↓
[夜间审理] → 每日自动整理记忆库
```

## 🔒 安全考虑

- ✅ 无外部网络请求
- ✅ 所有文件操作限制在项目目录
- ✅ 无危险系统调用
- ✅ 敏感信息不硬编码
- ✅ 日志轮转防止磁盘溢出

## 📝 记忆存储

| 文件/目录 | 用途 |
|:---|:---|
| `MEMORY.md` | 长期记忆（用户画像、偏好） |
| `memory/YYYY-MM-DD.md` | 每日对话日志 |
| `memory/semantic/` | 语义摘要（Second Brain生成） |
| `memory/logs/` | 系统日志（10MB轮转） |
| `memory/feedback.json` | 用户反馈记录 |
| `memory/cases/` | 成功案例库 |

## 🤝 贡献

欢迎提交Issue和PR！

## 📄 许可证

MIT License

---

*为阿伟定制的记忆系统* 🐾
