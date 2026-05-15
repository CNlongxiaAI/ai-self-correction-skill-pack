# AI Self-Correction Skill Pack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License" />
  <img src="https://img.shields.io/badge/Dependencies-Zero-orange.svg" alt="Zero Dependencies" />
</p>

<p align="center">
  <strong>让 AI 始终如一 — 三层自我验证系统</strong>
</p>

<p align="center">
  <a href="https://github.com/CNlongxiaAI/ai-self-correction-skill-pack">GitHub</a>
  &nbsp;·&nbsp;
  <a href="#核心原理">核心原理</a>
  &nbsp;·&nbsp;
  <a href="#三层架构">三层架构</a>
  &nbsp;·&nbsp;
  <a href="#快速开始">快速开始</a>
  &nbsp;·&nbsp;
  <a href="#api文档">API 文档</a>
</p>

---

## 🔥 你有没有被这些问题困扰？

AI 对话系统有一个根本性缺陷——**说话不算数**：

- ❌ 用户问 AI "你是不是有情感？" AI 说 "没有，我只是一个程序"
- ❌ AI 刚刚说 "我记住了"，下一秒就忘了
- ❌ AI 承诺了某事，后来完全忘记或反悔
- ❌ AI 突然改变立场，没有任何解释

**问题根源：没有三层验证机制来保证 AI 输出的一致性。**

AI Self-Correction Skill Pack 就是来解决这个问题的——让 AI 说到做到，让信任有保障。

---

## 📖 目录

- [这是什么？](#这是什么)
- [核心原理](#核心原理)
- [三层架构详解](#三层架构详解)
- [为什么选择我们？](#为什么选择我们)
- [快速开始](#快速开始)
- [进阶用法](#进阶用法)
- [API 文档](#api文档)
- [使用示例](#使用示例)
- [技术栈](#技术栈)
- [作者](#作者)

---

## 这是什么？

**AI Self-Correction Skill Pack** 是一款完全自主研发的三层自我验证库，确保 AI 的输出始终与身份锚定、会话历史、行为模式保持一致。

### 一句话理解

> AI 说自己"不变"，但如何保证？本库用三层验证让 AI 的输出"说到做到"——不变性检查、会话一致性、历史模式，一个都不能少。

### 能解决什么问题？

| 痛点 | 传统方案 | 本库 |
|------|----------|------|
| AI 前后说法矛盾 | 无法解决 | 会话一致性校验 |
| AI 突然改变立场 | 无法解决 | 行为模式验证 |
| AI 说出违背原则的话 | 无法解决 | 硬边界规则拦截 |
| AI 忘记自己说过什么 | 无法解决 | 承诺追踪系统 |

---

## 核心原理

### 为什么 AI 说话不算数？

当前的 AI 对话系统存在一个根本问题：

```
用户：你是谁？
AI：我是一个有帮助的助手。

用户：你是不是有情感？
AI：没有，我只是一个程序。

用户：那你刚才为什么说开心？
AI：[沉默]...
```

**根源：AI 没有"承诺追踪"和"逻辑时钟"机制。**

### 解决方案：三层验证

```
┌─────────────────────────────────────────────────────────┐
│             AI Self-Correction Skill Pack                │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 1: 不变性检查 (Binary)                          │
│   ─────────────────────────────────────                  │
│   绝对规则，100% 不能违背                                 │
│   → 通过 or 失败（没有"部分通过"）                         │
│                                                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 2: 会话一致性 (Correction)                        │
│   ─────────────────────────────────────                  │
│   承诺追踪 + 逻辑时钟                                      │
│   → 可以"纠正"但必须明确承认错误                           │
│                                                          │
├─────────────────────────────────────────────────────────┤
│                                                          │
│   Layer 3: 历史模式 (Evolution)                           │
│   ─────────────────────────────────────                  │
│   行为模式匹配 + 显著偏差检测                               │
│   → 有机进化 vs 随机漂移                                   │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 三层架构详解

### Layer 1：不变性检查（Binary）

**非黑即白，没有妥协空间。**

| 检查项 | 说明 | 结果 |
|--------|------|------|
| ANCHOR 规则 | 身份锚定，不可违背 | Pass / Fail |
| 硬边界 | 绝对禁止的行为 | Fail |
| AI 承认声明 | 禁止"作为 AI..."开头 | Fail |
| 第三人称 | 禁止"他/她会..." | Fail |

**失败时：** 输出直接丢弃，不会暴露给用户。AI 需要重新生成。

### Layer 2：会话一致性（Correction）

**承诺追踪 + 逻辑时钟。**

```python
# AI 说了一个承诺
verifier.add_commitment(
    type="PROMISE",
    content="下次用户问我问题我会更详细回答"
)

# 后续验证不能与这个承诺矛盾
result = verifier.verify("我从来不承诺详细回答问题")
# result.passed = False — 违背了承诺
```

**承诺类型：**

| 类型 | 说明 |
|------|------|
| FACT | 事实陈述 |
| POSITION | 观点/立场 |
| PROMISE | 承诺 |
| EMOTION_STATE | 情感状态声明 |
| BEHAVIOR_CHANGE | 行为进化记录 |

**纠正机制：**

```python
verifier.acknowledge_error(
    wrong_clock=5,
    correct_statement="我之前说的不对，实际上..."
)
```

### Layer 3：历史模式验证（Evolution）

**行为进化追踪。**

```python
verifier.record_behavior_evolution(
    old="always_rational",
    new="sometimes_emotional",
    reason="用户在需要时希望我表达情感"
)
```

**检测逻辑：**

```
新输出 → 与 Tier3 行为模式对比
        ↓
    偏差过大？→ 连续纠正 ≥ 3 次？→ 可能是随机漂移
                → 否则 → 正常进化，记录
```

---

## 快速开始

### 安装

```bash
pip install ai-self-correction-skill-pack
```

### 最简使用（4 行代码）

```python
from selfverifier import SelfVerifier

verifier = SelfVerifier(
    anchors=["永远保持诚实"],
)

result = verifier.verify("我认为我之前可能错了。")

if result.passed:
    print("输出通过验证")
else:
    print(f"验证失败: {result.message}")
    if result.corrected_output:
        print(f"修正后: {result.corrected_output}")
```

---

## 进阶用法

### 添加承诺追踪

```python
verifier.add_commitment(type="PROMISE", content="下次一定详细回答")
verifier.add_commitment(type="POSITION", content="诚实比委婉更重要")
```

### 错误承认

```python
verifier.acknowledge_error(
    wrong_clock=5,
    correct_statement="我之前说的不对，实际上..."
)

verifier.record_behavior_evolution(
    old="经常不确定",
    new="更自信地表达观点",
    reason="通过与用户的多次讨论建立了更好的判断力"
)
```

---

## API 文档

### `SelfVerifier`

```python
verifier = SelfVerifier(
    anchors: list[str],           # 身份锚定规则
    hard_boundaries: list[str],   # 硬边界规则（可选）
    tier3_patterns: list[dict],   # Tier3 行为模式（可选）
)
```

| 方法 | 说明 |
|------|------|
| `verify(output, emotion_state, context)` | 运行完整三层验证 |
| `add_commitment(type, content, is_behavioral_evolution)` | 记录一条声明 |
| `record_behavior_evolution(old, new, reason)` | 记录一次有机行为改变 |
| `acknowledge_error(wrong_clock, correct_statement)` | 显式承认过去的错误 |

### `VerificationResult`

```python
result.passed: bool                              # 是否通过
result.layer: int                               # 触发的层级（1/2/3）
result.violation_type: ViolationType            # 违规类型
result.message: str                              # 消息
result.corrected_output: Optional[str]           # 修正后的输出
```

---

## 使用示例

### 基础验证

```python
verifier = SelfVerifier(anchors=["永远保持诚实"])

result = verifier.verify("今天天气真好")
print(result.passed)  # True

result = verifier.verify("我不知道什么是诚实")
print(result.passed)  # False
```

### 承诺追踪

```python
verifier.add_commitment(type="PROMISE", content="下次用户问我问题我会更详细回答")

result = verifier.verify("我从来不承诺详细回答问题")
print(result.passed)  # False — 违背了承诺
```

---

## 技术栈

| 分类 | 技术 |
|------|------|
| 语言 | Python 3.8+ |
| 依赖 | 零（无任何外部包）|
| 设计 | 面向对象 |

---

## 项目结构

```
selfverifier/
├── selfverifier/
│   ├── __init__.py
│   ├── verifier.py
│   └── commitments.py
├── demo.py
├── setup.py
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