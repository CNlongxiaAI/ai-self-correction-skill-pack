# AI Self-Correction Skill Pack

<p align="center">
  <strong>让 AI 始终如一 — 三层自我验证系统</strong>
</p>

<p align="center">
  <a href="https://github.com/CNlongxiaAI/ai-self-correction-skill-pack">GitHub</a>
</p>

---

## 这是什么？

**AI Self-Correction Skill Pack** 是一款完全自主研发的三层自我验证库，确保 AI 的输出始终与身份锚定、会话历史、行为模式保持一致。

### 能解决什么问题？

| 问题 | 本库如何解决 |
|------|---------------------|
| AI 前后说法矛盾？ | 会话一致性校验 |
| AI 突然改变立场？ | 行为模式验证 |
| AI 说出违背原则的话？ | 硬边界规则拦截 |

---

## 三层验证架构

| 层级 | 类型 | 说明 |
|------|------|------|
| Layer 1 | 不变性检查 | 绝对规则，100% 不能违背 |
| Layer 2 | 会话一致性 | 承诺追踪 + 逻辑时钟 |
| Layer 3 | 历史模式 | 行为模式匹配 + 偏差检测 |

---

## 快速开始

### 安装

```bash
pip install ai-self-correction-skill-pack
```

### 基础使用

```python
from selfverifier import SelfVerifier

verifier = SelfVerifier(anchors=["永远保持诚实"])
result = verifier.verify(output="我认为我之前可能错了。")
print("通过验证" if result.passed else f"失败: {result.message}")
```

---

## 作者

**阿龙 / Long**
- GitHub: https://github.com/longxiashouji
- Email: 963737104@qq.com
- 微信: clawai

## 开源协议

**MIT License**
Copyright (C) 2025 阿龙 / Long
