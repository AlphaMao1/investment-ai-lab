# 公开市场 30 日多源边际变化雷达（`investment-last30days`）

[English](marginal-change-radar.md) | **简体中文**

> **状态**：`In Development`（架构预留页 · 开发中，待核心评测与公开案例验收完成后开放完整说明与演示）

## 1. 目标定位

面向公开市场上市公司与重点赛道，构建平台无关的 **30 日多源边际变化扫描引擎**，解决二级基本面研究“公告、财报会纪要、产业链资讯与技术社区讨论割裂，难以快速识别近 30 天真正改变盈利预期的增量信号”的问题。

## 2. 计划中的核心架构边界

- **多源声明式接入**：基于统一 YAML 配方抓取公开披露、新闻快讯与音视频转写文本，保留时间窗口与原文出处哈希。
- **边际变化聚类（而非新闻摘要堆砌）**：按研究对象与核心假设维度去重，区分“既有共识复述”与“改变基本面假设的边际增量”。
- **下游可插拔**：输出结构化 JSON / Markdown 增量包，可直接喂给 [`research-studio`](https://github.com/AlphaMao1/research-studio) 的隔离探索回合，或 [`position-thesis-monitor`](../modules/position-thesis-monitor/) 的持仓监控流。

---

*本页面为在研项目架构预留位，待功能验收后补充实跑架构图与公开标的样张。*

[← 返回 Investment AI Lab](../README.zh-CN.md)
