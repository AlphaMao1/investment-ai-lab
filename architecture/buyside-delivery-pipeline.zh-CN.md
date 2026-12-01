# 买方单一事实源与原生 Word / PPTX 交付流水线

[English](buyside-delivery-pipeline.md) | **简体中文**

> **状态**：`Private · Production System`（不开源源码与任何机构模板；本页仅展示通用系统架构与防漂移机制）

![Buy-Side Delivery Pipeline Architecture](../showcase/exhibit_05_buyside_pipeline.png)

## 1. 解决的核心投研痛点

在一级与二级机构的项目推进中，材料会跨越多轮访谈、尽调补数与上会修订，传统“AI 直接生成 Word/PPT”存在三个致命顽疾：
1. **多交付物口径分裂**：底稿更新了营收、股权或估值假设，但立项 Word、汇报 PPT 和核心纪要各自维护，上会前夕频繁“打架”。
2. **人工修订被 AI 二次覆盖**：投资人手工精修过 Word 里的措辞、风险披露和脚注后，再用 AI 改稿往往直接丢掉人工修改痕迹，甚至破坏原生脚注分隔线。
3. **跨行业汇报失焦**：面向不同赛道出身的评审，AI 容易堆砌“政策 + CAGR”套话或把技术细节压成小字墙，却没先把底层的物理/商业推理尺子交到观众手里。

## 2. 系统三层架构

```mermaid
flowchart TB
    subgraph CP["Layer 1 · Canonical Control Plane（单一事实源）"]
      F["project-facts.current.json<br/>结构化核心事实与口径"]
      S["sources/source-manifest.jsonl<br/>来源分级与公开/非公开脱敏边界"]
      Q["requests/<br/>带 base_facts_hash 的变更请求队列"]
    end

    subgraph DEL["Layer 2 · 只读消费交付层（Read-Only Consumers）"]
      W["Native Word (OOXML) Chain<br/>写前一手源 Gate · 原生 Track Changes · proposal.fact-map.json"]
      P["Native 16:9 PPTX Chain<br/>认知搭桥分镜 · 瑞士网格 · 13 类代码绘图 · deck.fact-map.json"]
    end

    subgraph QA["Layer 3 · 自动化验收门禁（Verification Gates）"]
      G1["脱敏与阶段称谓黑名单扫描"]
      G2["异构模型只读交叉复核"]
      G3["Word / PowerPoint COM 真机渲染视觉冷读"]
    end

    CP -->|"只读消费 + Hash 校验"| DEL
    DEL -.->|"发现事实变动仅提交变更单"| Q
    DEL --> QA
```

## 3. 核心防幻觉与工程机制

- **所有权严格隔离与 `base_facts_hash` 锁**：事实库（Control Plane）与表达层（Word / PPTX）解耦。下游交付流水线只能只读消费最小事实快照；任何在写稿过程中发现的新数据或口径修正，必须携带 `base_facts_hash` 向事实库提交变更请求，杜绝静默改写。
- **写前高风险硬数据一手源快检 Gate**：落笔前自动识别来自二手行研摘录或公司 BP 的高风险硬数据（竞品参数、最新估值时点、汇率换算、算术比率），强制回溯公开工商/披露或一手出处核对。
- **原生 OOXML Track Changes 迭代**：人工修订后的 `.docx` 成为新基线；程序先做结构化 Diff 识别全部人工改动，再通过底层 `<w:del>` / `<w:ins>` 节点以 Word 原生修订模式落盘，100% 保留人工修改与原生脚注。
- **认知搭桥与真机渲染冷读**：PPTX 全程 100% 原生可编辑组件与代码绘图（拒绝整页贴 AI 生图），生成 `deck.fact-map.json` 逐页回溯事实来源，并通过真机 COM 导出 PDF/PNG 逐页检查溢字、窄列折行与版面留白。

---

[← 返回 Investment AI Lab](../README.zh-CN.md)
