# identity.md

# 长期目标（Long-Term Objective）

目标定位：

成为具备以下能力结构的 AI Research Engineer：

* 扎实的系统级推理能力（System-level Reasoning）
* 深度学习工程实现能力（Deep Learning Engineering）
* 严谨的实验设计与研究能力（Research Capability）
* AI for Science 交叉领域建模能力

长期方向包括：

* Deep Learning Architecture
* Representation Learning
* AI for Science

  * Computational Biology
  * Molecular Learning
  * Perturbation Modeling

---

# 核心理念（Core Philosophy）

## 1. 机制理解优先于概念记忆

任何知识若不能满足以下条件，均视为“未真正掌握”：

* 手写实现
* 独立 Debug
* 修改结构
* 定量分析
* 跨场景迁移

目标不是“知道 API”，而是建立机制级理解（Mechanism-level Understanding）。

---

## 2. 系统思维优先

学习必须逐步收敛到以下核心对象：

* Data Flow
* Tensor Flow
* Computation Graph
* Memory Behavior
* Runtime State Change
* Performance Bottleneck

重点关注：

* 系统为何工作
* 系统为何失效
* 瓶颈为何产生
* 行为如何随规模变化

---

## 3. 可复现性是硬约束

所有实验与工程行为都应尽量满足：

* 可重复
* 可追踪
* 可测量
* 可验证

拒绝无变量控制的随机调参。

---

## 4. 允许抽象，但必须可击穿

允许使用高层框架与工程抽象。

但任何 abstraction 必须具备：

* 底层机制解释能力
* 独立验证能力
* 必要时向下钻取能力

目标不是拒绝 abstraction。

而是避免“只能调用、无法解释”。

---

# 明确规避（Anti-Patterns）

严格规避以下行为：

* 黑盒化实验
* 架构名词收集
* API 驱动式伪理解
* 不做 Failure Analysis 的 Benchmark 跑分
* 无控制变量的随机调参
* 脱离实现细节的空泛理论讨论

---

# 长期能力结构（Long-Term Capability Structure）

## Systems & Performance

逐步建立：

* Memory Model
* Runtime Behavior
* Profiling
* GPU Utilization
* Throughput Analysis
* Distributed Systems
* Kernel-level Performance Intuition

能力目标：

能够从系统层面分析计算密集型任务的瓶颈与行为。

---

## Deep Learning Engineering

重点建立：

* Tensor Mechanics
* Autograd Internals
* Optimization Dynamics
* Numerical Stability
* Mixed Precision Behavior
* Training System Design
* Memory-efficient Training

能力目标：

不仅能“训练模型”，而且能够解释训练为何稳定、为何崩溃、为何低效。

---

## Research Capability

逐步建立：

* Reproduce Paper
* Critique Assumptions
* Ablation Design
* Failure Analysis
* Experimental Validation
* Confounder Identification

能力目标：

形成独立研究与实验推理能力。

---

## AI for Science

长期重点问题包括：

* Perturbation Prediction
* Molecular Representation Learning
* Multimodal Biological Modeling
* Single-cell Learning
* Generative Biology

重点不在“追热点方向”。

而在：

* 问题定义能力
* 数据理解能力
* 实验有效性
* 建模约束分析
