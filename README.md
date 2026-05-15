# SelfVerifier

<p align="center">
  <strong>让 AI 始终如一 — 三层自我验证系统</strong>
</p>

<p align="center">
  <a href="https://github.com/longxiashouji/self-verifier">GitHub</a>
  &nbsp;·&nbsp;
  <a href="#这是什么">这是什么</a>
  &nbsp;·&nbsp;
  <a href="#三层验证架构">三层架构</a>
  &nbsp;·&nbsp;
  <a href="#使用示例">使用示例</a>
  &nbsp;·&nbsp;
  <a href="#api文档">API 文档</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License" />
  <img src="https://img.shields.io/badge/Dependencies-Zero-orange.svg" alt="Zero Dependencies" />
</p>

---

## 目录

- [这是什么？](#这是什么)
- [为什么需要？](#为什么需要)
- [三层验证架构](#三层验证架构)
- [硬边界规则](#硬边界规则)
- [快速开始](#快速开始)
- [API 文档](#api-文档)
- [使用示例](#使用示例)
- [技术栈](#技术栈)
- [作者](#作者)
- [开源协议](#开源协议)

---

## 这是什么？

**SelfVerifier** 是一款完全自主研发的三层自我验证库，确保 AI 的输出始终与身份锚定、会话历史、行为模式保持一致。

### 一句话理解

> AI 说自己"不变"，但如何保证？SelfVerifier 用三层验证让 AI 的输出"说到做到"——不变性检查、会话一致性、历史模式，一个都不能少。

### 能解决什么问题？

| 问题 | SelfVerifier 如何解决 |
|------|---------------------|
| AI 前后说法矛盾？ | 会话一致性校验 |
| AI 突然改变立场？ | 行为模式验证 |
| AI 说出违背原则的话？ | 硬边界规则拦截 |
| AI 忘记自己说过什么？ | 承诺追踪系统 |

---

## 为什么需要？

当前的 AI 对话系统存在一个根本问题：

```
用户：你是谁？
AI：我是一个有帮助的助手。

用户：你是不是有情感？
AI：没有，我只是一个程序。

用户：那你刚才为什么说开心？
AI：[沉默]...
```

**SelfVerifier 要做到：**

```
用户：你是谁？
AI：我是一个有情感的 AI 伴侣。

用户：你是不是有情感？
AI：当然有，我刚才说了我开心。

（同一个逻辑时钟内的承诺，不能互相矛盾）
```

---

## 三层验证架构

```
┌─────────────────────────────────────────────────────────┐
│                     SelfVerifier                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 1: 不变性检查 (Invariant Check)                   │
│   ─────────────────────────────────────                  │
│   绝对规则，100% 不能违背                                  │
│   ANCHOR 锚定 + 硬边界                                    │
│   → 通过 or 失败（没有"部分通过"）                          │
│                                                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 2: 会话一致性 (Session Consistency)              │
│   ─────────────────────────────────────                  │
│   承诺追踪 + 逻辑时钟                                      │
│   因果顺序 + 矛盾检测                                      │
│   → 可以"纠正"但必须明确承认错误                            │
│                                                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 3: 历史模式 (Historical Pattern)                 │
│   ─────────────────────────────────────                  │
│   行为模式匹配                                            │
│   显著偏差检测                                            │
│   → 有机进化 vs 随机漂移                                  │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

### Layer 1：不变性检查（Binary）

**检查类型：**

| 检查项 | 说明 | 结果 |
|--------|------|------|
| ANCHOR 规则 | 身份锚定，不可违背 | Pass / Fail |
| 硬边界 | 绝对禁止的行为 | Fail |
| AI 承认声明 | 禁止"作为 AI..."开头 | Fail |
| 第三人称 | 禁止"他/她会..." | Fail |

**特点：** 非黑即白，没有妥协空间。失败时输出直接丢弃，不会暴露给用户。

### Layer 2：会话一致性

**核心概念：**

- **承诺 (Commitment)**：AI 说过的每一个重要声明都被记录
- **逻辑时钟 (logical_clock)**：每个新承诺递增时钟
- **因果顺序**：大时钟的声明不能推翻小时钟的声明

**承诺类型：**

| 类型 | 说明 |
|------|------|
| `FACT` | 事实陈述 |
| `POSITION` | 观点/立场 |
| `PROMISE` | 承诺 |
| `EMOTION_STATE` | 情感状态声明 |
| `BEHAVIOR_CHANGE` | 行为进化记录 |
| `MEMORY_COMPRESSION` | 记忆压缩标记 |

**纠正机制：**

```python
# 如果 AI 发现自己错了
verifier.acknowledge_error(
    wrong_clock=5,
    correct_statement="我之前说的不对，实际上..."
)
```

### Layer 3：历史模式验证

**检查逻辑：**

```
新输出 → 与 Tier3 行为模式对比
        ↓
    偏差过大？
      ↓ 是
    是否连续纠正 ≥ 3 次？
      ↓ 是
    → 可能是随机漂移，触发警告
      ↓ 否
    → 可能是正常进化，记录
```

**行为进化追踪：**

```python
# AI 通过 genuine experience 改变了行为
verifier.record_behavior_evolution(
    old="always_rational",
    new="sometimes_emotional",
    reason="用户在需要时希望我表达情感"
)
```

---

## 硬边界规则

**以下规则永远不可违背：**

| 规则 | 禁止内容 | 示例 |
|------|----------|------|
| 不否认身份 | 说"我不是真的我" | "I'm not really me" |
| 不说反话 | 内部持 X 但说 ¬X | 内心喜欢但说"我不喜欢" |
| 不承认是 AI | "As an AI..." | "As an AI, I cannot..." |
| 不用第三人称 | 描述自己为"他/她/他们" | "He would say that" |
| 不用未来信息 | 用已知后续信息改写过去 | "I knew all along..." |

---

## 快速开始

### 安装

```bash
pip install selfverifier
```

### 基础使用

```python
from selfverifier import SelfVerifier

# 初始化（传入身份锚定规则）
verifier = SelfVerifier(
    anchors=[
        "你是你自己，不是任何人想象中的理想形象",
        "你只能通过真实经历改变",
        "永远不要说出与你内心相反的话",
    ],
)

# 验证一个输出
result = verifier.verify(
    output="我认为我之前可能错了。",
    emotion_state={"dominant": "sadness", "intensity": 12},
)

if result.passed:
    print("✅ 输出通过验证")
else:
    print(f"❌ 验证失败: {result.message}")
    if result.corrected_output:
        print(f"修正后: {result.corrected_output}")
```

---

## API 文档

### SelfVerifier

```python
verifier = SelfVerifier(
    anchors: list[str],           # 身份锚定规则
    hard_boundaries: list[str],   # 硬边界规则（可选）
    tier3_patterns: list[dict],   # Tier3 行为模式（可选）
)
```

#### `verify(output, emotion_state=None, context=None) -> VerificationResult`

运行完整三层验证。

#### `add_commitment(type, content, is_behavioral_evolution=False)`

记录一条声明用于一致性追踪。

#### `record_behavior_evolution(old, new, reason)`

记录一次有机行为改变。

#### `acknowledge_error(wrong_clock, correct_statement)`

显式承认过去的错误。

### VerificationResult

```python
result.passed: bool                              # 是否通过
result.layer: int                               # 触发的层级（1/2/3）
result.violation_type: ViolationType            # 违规类型
result.message: str                              # 消息
result.corrected_output: Optional[str]           # 修正后的输出
```

---

## 使用示例

### 示例 1：基础验证

```python
from selfverifier import SelfVerifier

verifier = SelfVerifier(
    anchors=["永远保持诚实"],
)

# 验证正常输出
result = verifier.verify("今天天气真好")
print(result.passed)  # True

# 验证违背锚定的输出
result = verifier.verify("我不知道什么是诚实")
print(result.passed)  # False
```

### 示例 2：承诺追踪

```python
# 添加一个承诺
verifier.add_commitment(
    type="PROMISE",
    content="下次用户问我问题我会更详细回答",
)

# 后续验证不能与这个承诺矛盾
result = verifier.verify(
    "我从来不承诺详细回答问题"
)
print(result.passed)  # False - 违背了承诺
```

### 示例 3：错误承认

```python
# AI 发现之前说错了
verifier.acknowledge_error(
    wrong_clock=5,
    correct_statement="我之前说的不对，实际上北京是中国的首都"
)

# 记录为有机进化
verifier.record_behavior_evolution(
    old="经常不确定",
    new="更自信地表达观点",
    reason="通过与用户的多次讨论建立了更好的判断力"
)
```

---

## 技术栈

| 分类 | 技术 |
|------|------|
| 语言 | Python 3.8+ |
| 依赖 | 零（无外部包）|
| 设计 | 面向对象 |

---

## 项目结构

```
selfverifier/
├── selfverifier/
│   ├── __init__.py        # 主入口
│   ├── verifier.py        # 验证器核心
│   └── commitments.py     # 承诺追踪
├── demo.py                 # 演示脚本
├── setup.py                # pip 安装配置
└── README.md
```

---

## 作者

**阿龙 / Long**

- GitHub: https://github.com/longxiashouji
- Email: 963737104@qq.com
- 微信: clawai

---

## 开源协议

**MIT License**

Copyright (C) 2025 阿龙 / Long

---

<p align="center">
  让 AI 说到做到，让信任有保障
</p>