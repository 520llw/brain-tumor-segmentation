# 完全自主记忆系统架构 v3.0 - 技术规范

## 系统架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                        用户交互层                                │
│                    (对话输入/输出)                               │
└──────────────────────────┬──────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│                      实时处理引擎                                │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐ │
│  │ 模糊度检测   │ 关键信息提取 │ 满意度触发   │ 满意度检测   │ │
│  │ autonomous   │ consciousness│ satisfaction │ ambiguity    │ │
│  │ _core.py     │ _engine     │ _trigger.py  │ _detector    │ │
│  └──────┬───────┴──────┬───────┴──────┬───────┴──────┬───────┘ │
│         │              │              │              │         │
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
│  │ nightly      │ promote      │ identify     │ detect       │ │
│  │ _review.py   │ _temp        │ _gaps        │ _conflicts   │ │
│  └──────────────┴──────────────┴──────────────┴──────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

## 模块职责

### 1. autonomous_core.py - 自主意识核心
**职责**: 实时分析用户输入，提取信息，检测模糊度

**接口**:
```python
process_user_input(text: str) -> Dict
_save_immediately(info: Dict)
_detect_ambiguity(text: str) -> List[Dict]
```

**输出**:
- action: "respond" | "ask_clarification" | "notify_saved"
- saved_info: 已保存的关键信息
- questions: 需要询问的问题列表

### 2. nightly_review.py - 夜间审理引擎
**职责**: 每日自动整理记忆库

**接口**:
```python
run_full_review() -> str  # 返回日报
_merge_duplicates() -> List
_promote_temp_memories() -> List
_identify_knowledge_gaps() -> List[str]
_detect_conflicts() -> List[Dict]
```

**触发**: 用户说"今天结束"或手动调用

### 3. self_review.py - 自我复盘引擎
**职责**: 任务后自动评估和改进

**接口**:
```python
start_task(task_type: str, description: str)
record_step(step: str, duration: float)
review_task(result: str, user_satisfaction: Optional[str]) -> Dict
```

**评估维度**:
- 完整性 (completeness)
- 效率 (efficiency)
- 质量 (quality)

### 4. satisfaction_trigger.py - 满意度触发器
**职责**: 在满足条件时自动询问用户满意度

**触发条件**:
- 任务完成后 (5分钟冷却)
- 对话超过20轮
- 检测到负面信号
- 每30分钟周期性检查

### 5. memory_manager_v3.py - 统一管理器
**职责**: 整合所有模块，提供统一接口

## 数据流

### 正常对话流
```
用户输入
    ↓
[autonomous_core] 处理
    ├── 提取关键信息 → 保存到 MEMORY.md
    ├── 检测模糊度 → 决定是否询问
    └── 通知用户已保存
    ↓
生成回复
    ↓
[satisfaction_trigger] 检查
    └── 满足条件？→ 询问满意度
```

### 任务执行流
```
开始任务
    ↓
[self_review] start_task()
    ↓
执行步骤
    ↓
[self_review] record_step()
    ↓
任务完成
    ↓
[self_review] review_task()
    ├── 自我评估
    ├── 发现问题
    └── 生成改进建议
    ↓
[satisfaction_trigger] 询问满意度
    ↓
保存复盘到 memory/self_reviews.json
```

### 夜间审理流
```
用户说"今天结束"
    ↓
[nightly_review] run_full_review()
    ├── 合并重复记忆
    ├── 升级临时记忆
    ├── 发现知识缺口 → 创建学习计划
    ├── 检测矛盾记忆
    └── 生成日报
    ↓
生成 semantic/YYYY-MM-DD-summary.md
```

## 错误处理策略

### 1. 模块级错误处理
每个模块的公开方法都应包含 try-except:
```python
def public_method(self, ...):
    try:
        # 核心逻辑
        return result
    except Exception as e:
        self._log_error(f"Error in public_method: {e}")
        return default_value  # 返回默认值，不中断流程
```

### 2. 文件操作错误
- 文件不存在: 自动创建
- 权限错误: 记录日志，跳过
- 磁盘满: 提示清理旧文件

### 3. 依赖缺失
- 可选依赖缺失: 降级功能，继续运行
- 核心依赖缺失: 提示安装，优雅退出

## 配置管理

### 配置文件: config/memory_config.json
```json
{
    "autonomous": {
        "ambiguity_threshold": 3,
        "strong_signals": ["记住", "以后", "我喜欢"],
        "auto_save_enabled": true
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

## 日志规范

### 日志级别
- DEBUG: 详细的处理过程
- INFO: 重要的状态变更
- WARNING: 需要注意的问题
- ERROR: 错误但不影响核心功能
- CRITICAL: 严重错误，需要人工干预

### 日志文件
- `memory/ai_consciousness.log` - 自主意识日志
- `memory/nightly_review.log` - 夜间审理日志
- `memory/self_review.log` - 自我复盘日志

## 性能优化

### 1. 延迟加载
- 大文件不一次性读取
- 使用生成器处理长列表

### 2. 缓存
- 频繁读取的配置缓存到内存
- 文件修改时间检查，避免重复读取

### 3. 异步处理
- 夜间审理可异步执行
- 日志写入使用缓冲

## 安全考虑

### 1. 文件安全
- 不写入系统目录
- 敏感信息（API key）不记录

### 2. 输入验证
- 正则表达式验证输入格式
- 长度限制防止溢出

### 3. 权限最小化
- 只读写必要的文件
- 不执行外部命令

## 测试策略

### 单元测试
- 每个模块独立测试
- Mock 外部依赖

### 集成测试
- 模块间交互测试
- 完整流程测试

### 性能测试
- 大文件处理性能
- 内存使用监控

## 未来扩展

### 1. 向量检索 (RAG)
- 语义搜索记忆
- 相似度匹配

### 2. 机器学习
- 预测用户需求
- 自动优化策略

### 3. 多模态
- 图片记忆
- 音频记忆

---

*架构版本: v3.0*
*最后更新: 2026-03-24*
