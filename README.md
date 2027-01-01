# 🔬 大学物理实验理论 · 1天速通交互复习平台 (Physics Experiment Study Hub)

专为电子科技大学《大学物理实验 I》期末理论笔试打造的**零依赖交互式复习与刷题平台**。集成了 **1 天冲刺复习计划、91 道真题与习题课母题库、不确定度与最小二乘法分步核验器、Markdown + KaTeX 双栏实时笔记**。

## ✨ 核心特性

- **📅 1 天速通冲刺计划**：按上午 / 下午 / 晚上拆分为 6 个实战 Phase，覆盖概念、仪器误差表、有效数字、不确定度框架、最小二乘法、作图规范与两套近两年真题全真模考。
- **📝 91 道全真题库在线刷题**：
  - 完整收录王焕文老师习题课 46 道母题 + 2023–2024 期末 A 卷（22 题）+ 2024–2025 期末 A 卷（24 题）。
  - 支持按 **6 大考点模块 / 来源 / 题型 / 错题本** 多维筛选；选择题自动判分并实时记录掌握率与错题本。
  - 所有综合计算题均经过 Python 精确验算，并标注阅卷减分制扣分红线。
- **📖 左右分屏实时笔记（Vertin 暗色主题）**：
  - 刷题核对答案时，右侧笔记自动跳转并高亮对应考点章节。
  - 完整收录老师总结的「不确定度总框架图」「常用传递公式表」「常见仪器误差与估读误差表」「作图 6 要素防扣分清单」。
  - 本地启动服务时支持在线编辑 Markdown 并 `Ctrl + S` 实时写回本地。
- **🧮 不确定度 & 最小二乘法核验器**：
  - 一键载入真题或自定义实验数据，实时计算 $\bar{x}, u_A, u_B, \sigma_{\text{直}}$、间接相对/绝对不确定度。
  - 最小二乘法自动保留 5–6 位中间值（$\bar{x}, \bar{y}, \overline{xy}, \overline{x^2}$），输出精确 $a, b$、首尾斜率有效位数参考及规范 `×` 描点拟合直线 SVG 预览图。
- **⚡ 双模运行**：既可本地运行 `python server.py`（支持编辑笔记与本地持久化），也支持直接部署 **GitHub Pages** 纯静态在线刷题（进度自动保存至浏览器 `localStorage`）。

## 🚀 快速开始

### 方式一：本地运行（推荐，完整功能）
需要 Python 3.8+（零第三方依赖，仅使用标准库）：

```bash
git clone https://github.com/Luxury37/physics-exp-study-hub.git
cd physics-exp-study-hub
python server.py
```

Windows 用户也可直接双击 `start.bat`，随后浏览器访问：http://127.0.0.1:8766

### 方式二：GitHub Pages 纯静态部署
在仓库 **Settings → Pages → Source** 中选择 `main` 分支根目录，即可一键获得纯静态在线刷题网址。

## 📁 项目结构

```text
physics-exp-study-hub/
├── index.html          # 单页交互式前端（Vertin 暗色主题 + KaTeX + Marked + 计算核验器）
├── server.py           # 零依赖本地 Python HTTP 服务（默认端口 8766）
├── build_data.py       # 题库生成与 Python 数值验算脚本
├── start.bat           # Windows 一键启动脚本
├── data/
│   └── questions.json  # 91 道结构化真题与习题课母题
├── notes/              # 5 份结构化速查笔记与 1 天复习计划
└── assets/
    └── teacher_figs/   # 老师总结核心图表
```
