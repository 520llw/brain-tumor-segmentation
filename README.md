# 🧠 OpenClaw 完全自主记忆系统 v3.1

[![OpenClaw](https://img.shields.io/badge/Powered%20by-OpenClaw-blue)](https://github.com/openclaw/openclaw)
[![Python](https://img.shields.io/badge/Python-3.8%2B-green)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

> 为 OpenClaw AI 助手打造的**自主记忆管理系统**，实现真正的"记住-理解-优化"闭环。

---

## 🎯 什么是这个系统？

这是一个**让AI助手真正拥有记忆**的增强系统，专为 [OpenClaw](https://github.com/openclaw/openclaw) 设计。它不是简单的聊天记录保存，而是具备**自主意识**的智能记忆管理。

### 核心能力

| 能力 | 效果 | 示例 |
|:---|:---|:---|
| 🧠 **自主记忆** | 自动提取关键信息 | "记住我喜欢Python" → 永久保存 |
| 🔍 **模糊检测** | 识别不清晰指令，主动询问 | "优化一下" → "具体指什么？" |
| 📊 **满意度追踪** | 任务后自动询问反馈 | 持续优化服务质量 |
| 🌙 **夜间审理** | 每日自动整理记忆 | 去重、升级、发现知识缺口 |
| 🔄 **自我复盘** | 任务后自动评估 | 发现问题，提出改进建议 |

---

## ✨ 特性亮点

### 1. 真正的自主意识

```python
# 用户说
"把这个稍微优化一下"

# 系统检测模糊度，主动询问
🤔 我需要澄清:
1. 你希望的"稍微"具体到什么程度？
2. 你提到的"这个"具体指什么？
```

### 2. 智能信息提取

```python
# 用户说
"记住我喜欢Python，以后代码都用Python写，不要Java"

# 系统自动提取并保存
📝 我已自动记录:
   • 技术偏好: Python
   • 约束: 不使用Java
   (会自动应用到未来对话)
```

### 3. 满意度闭环

```python
# 任务完成后
任务完成！效果反馈如何？
[👍 满意] [👎 不满意] [💡 有建议]

# 根据反馈自动优化策略
```

### 4. 夜间自动整理

```bash
# 每晚自动运行
🌙 夜间记忆审理完成

今日成果:
- 整合原子笔记: 5条
- 合并重复记忆: 2组
- 升级长期记忆: 3条
- 发现知识缺口: 2个 → 已生成学习计划
```

---

## 🚀 快速开始

### 安装

```bash
# 克隆到 OpenClaw workspace
cd ~/.openclaw/workspace
git clone https://github.com/yourusername/brain-tumor-segmentation.git
cd brain-tumor-segmentation

# 无需额外依赖，纯Python标准库
python3 --version  # 3.8+
```

### 在 OpenClaw 中使用

#### 方式1：简单集成

在 `AGENTS.md` 或 `SOUL.md` 中添加：

```markdown
## 记忆系统配置

自动启用完全自主记忆系统 v3.1：
- 自动提取关键信息
- 检测模糊指令
- 任务后询问满意度
- 夜间自动整理记忆
```

#### 方式2：代码集成

```python
from memory_system.utils import (
    process_input,    # 处理输入（自动提取信息）
    start_task,       # 开始任务
    record_step,      # 记录步骤
    complete_task,    # 完成任务（触发复盘）
)

# 示例：处理用户输入
result = process_input("记住我喜欢Python")
# 自动保存到 MEMORY.md

# 示例：跟踪任务
start_task("code", "实现神经网络")
record_step("设计架构", 10.0)
record_step("编写代码", 30.0)
report = complete_task("代码完成")
# 自动生成复盘报告 + 询问满意度
```

---

## 📁 项目结构

```
brain-tumor-segmentation/
├── memory_system/              # 🧠 核心记忆系统
│   ├── core/                   # 自主意识引擎
│   │   └── autonomous_core.py     # 模糊检测 + 信息提取
│   ├── review/                 # 复盘系统
│   │   ├── nightly_review.py      # 夜间审理引擎
│   │   └── self_review.py         # 自我复盘引擎
│   ├── feedback/               # 反馈系统
│   │   ├── satisfaction_trigger.py # 满意度触发器
│   │   └── feedback_collector.py   # 反馈收集器
│   ├── utils/                  # 工具模块
│   │   ├── memory_controller.py    # 系统主控器
│   │   ├── config_manager.py       # 配置管理
│   │   ├── memory_logger.py        # 日志管理
│   │   └── memory_manager_v3.py    # 统一管理
│   └── tests/
│       └── test_memory_system.py   # 完整测试套件
├── docs/
│   └── ARCHITECTURE_SPEC.md    # 架构文档
├── MEMORY_SYSTEM_README.md     # 详细使用说明
└── requirements.txt            # 依赖（纯标准库）
```

---

## ⚙️ 配置指南

### 配置文件位置

`config/memory_config.json`

### 默认配置

```json
{
  "version": "3.1",
  "autonomous": {
    "ambiguity_threshold": 3,
    "strong_signals": [
      "记住[：:](.+?)(?=\\n|$|。|！)",
      "以后|下次|以后每次(.+?)(?=\\n|$|。|！)",
      "我(是|喜欢|偏好|讨厌|不用)(.+?)(?=\\n|$|。|！)"
    ],
    "auto_save_enabled": true,
    "notification_enabled": true
  },
  "satisfaction": {
    "long_conversation_threshold": 20,
    "periodic_check_interval": 1800,
    "task_cooldown": 300
  },
  "nightly_review": {
    "auto_trigger": true,
    "merge_duplicates": true,
    "promote_threshold": 0.8
  }
}
```

### 配置项说明

| 配置项 | 说明 | 默认值 |
|:---|:---|:---:|
| `ambiguity_threshold` | 模糊度检测阈值 | 3 |
| `auto_save_enabled` | 自动保存关键信息 | true |
| `long_conversation_threshold` | 长时间对话轮数 | 20 |
| `periodic_check_interval` | 周期性检查间隔(秒) | 1800 |
| `task_cooldown` | 任务冷却时间(秒) | 300 |

---

## 🔄 工作流详解

```
┌─────────────────────────────────────────────────────────────────┐
│                        用户交互层                                │
└──────────────────────────┬──────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│                      实时处理引擎                                │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐ │
│  │ 模糊度检测   │ 关键信息提取 │ 满意度触发   │ 满意度检测   │ │
│  └──────┬───────┴──────┬───────┴──────┬───────┴──────┬───────┘ │
│         └──────────────┴──────────────┴──────────────┘         │
│                           ↓                                    │
│                    记忆更新队列                                │
└──────────────────────────┬──────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│                      持久化存储层                                │
│  ┌────────────┬────────────┬────────────┬────────────┐        │
│  │ MEMORY.md  │ memory/    │ semantic/  │ atoms/     │        │
│  │ (长期记忆) │ (每日日志) │ (语义摘要) │ (原子笔记) │        │
│  └────────────┴────────────┴────────────┴────────────┘        │
└──────────────────────────┬──────────────────────────────────────┘
                           ↓ (每晚触发)
┌─────────────────────────────────────────────────────────────────┐
│                      夜间审理引擎                                │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐ │
│  │ 重复合并     │ 记忆升级     │ 缺口发现     │ 矛盾检测     │ │
│  └──────────────┴──────────────┴──────────────┴──────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🧪 测试

```bash
# 运行完整测试套件
cd brain-tumor-segmentation
python3 memory_system/tests/test_memory_system.py

# 预期输出
============================================================
🧠 记忆系统测试套件
============================================================

[测试] 配置管理器
  ✅ 获取配置成功
  ✅ 设置配置成功
  ✅ 默认值成功
  [通过] 配置管理器

[测试] 自主意识核心
  ✅ 关键信息提取成功
  ✅ 模糊度检测成功
  ✅ 正常输入处理成功
  [通过] 自主意识核心

... (7个模块全部通过)

============================================================
测试结果: 7 通过, 0 失败
============================================================
```

---

## 🔒 安全考虑

- ✅ **无外部网络请求** - 纯本地处理
- ✅ **文件操作受限** - 仅项目目录内
- ✅ **无危险调用** - 无 `rm -rf` / `eval()` / `exec()`
- ✅ **敏感信息保护** - 不硬编码API keys
- ✅ **日志轮转** - 10MB自动切分，防止磁盘溢出
- ✅ **输入验证** - 正则过滤，长度限制

---

## 📝 存储结构

| 文件/目录 | 用途 | 格式 |
|:---|:---|:---|
| `MEMORY.md` | 长期记忆（用户画像、偏好） | Markdown |
| `memory/YYYY-MM-DD.md` | 每日对话日志 | Markdown |
| `memory/semantic/` | 语义摘要 | Markdown |
| `memory/atoms/` | 原子笔记 | JSON |
| `memory/logs/` | 系统日志 | Text (轮转) |
| `memory/feedback.json` | 用户反馈记录 | JSON |
| `memory/cases/` | 成功案例库 | JSON |
| `config/memory_config.json` | 系统配置 | JSON |

---

## 🌟 使用场景

### 场景1：个性化编程助手

```python
# 用户初始设置
"记住我喜欢Python，代码风格要简洁，注释用中文"

# 之后每次生成代码
# 系统自动应用这些偏好
# 无需重复说明
```

### 场景2：长期项目管理

```python
# 第1天
"我们在做一个脑肿瘤分割项目"

# 第10天
"继续优化那个分割模型"
# 系统记得是哪个项目

# 第30天
"查看之前的架构设计"
# 系统能检索历史记录
```

### 场景3：持续自我优化

```python
# 任务1：用户说"不太满意，注释不够详细"
# 系统记录反馈

# 任务2：系统自动增加注释详细程度
# 用户说"满意"
# 系统确认这种风格

# 任务3：继续保持这种详细注释风格
```

---

## 🤝 为 OpenClaw 贡献

### 如何贡献

1. **Fork 仓库**
2. **创建分支** `git checkout -b feature/amazing-feature`
3. **提交更改** `git commit -m 'Add amazing feature'`
4. **推送分支** `git push origin feature/amazing-feature`
5. **创建 Pull Request**

### 贡献方向

- 🐛 **Bug修复** - 发现问题并修复
- ✨ **新功能** - 添加新的记忆策略
- 📖 **文档** - 完善使用说明
- 🧪 **测试** - 增加测试覆盖
- 🌍 **国际化** - 多语言支持

---

## 📚 相关资源

- [OpenClaw 官方仓库](https://github.com/openclaw/openclaw)
- [OpenClaw 文档](https://docs.openclaw.ai)
- [架构设计文档](docs/ARCHITECTURE_SPEC.md)
- [使用说明](MEMORY_SYSTEM_README.md)

---

## 🙏 致谢

- 感谢 [OpenClaw](https://github.com/openclaw/openclaw) 社区提供的优秀框架
- 感谢所有贡献者的支持和建议

---

## 📄 许可证

[MIT](LICENSE) © 2024 OpenClaw Community

---

<p align="center">
  <sub>Built with ❤️ for the OpenClaw community</sub>
</p>
