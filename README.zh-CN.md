<img src="assets/hero.zh.svg" width="100%" alt="Owner-Led App Refinement：用你的话来说，AI 做出你真正想要的样子。">

<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md)

**用你的话来说，AI 做出你真正想要的样子。**

这个 Agent Skill 适合不写代码、用 AI 从零做出并持续打磨自己 App 的人——从第一句话到每一次微调。它帮你把想法说清楚、拦住语音听写误写、每次只给一个改法、保住你喜欢的部分，并说明这两件事分别怎么验。

<p>
<img alt="Release" src="https://img.shields.io/github/v/release/zubin-li/owner-led-app-refinement-skill?style=flat-square&color=173d36&label=release">
<img alt="Agent Skill" src="https://img.shields.io/badge/Agent_Skill-5c8a70?style=flat-square">
<img alt="中英文" src="https://img.shields.io/badge/%E4%B8%AD%E6%96%87_%C2%B7_English-5c8a70?style=flat-square">
<img alt="给 App 主人" src="https://img.shields.io/badge/%E7%BB%99_App_%E4%B8%BB%E4%BA%BA-B5452D?style=flat-square">
<img alt="License" src="https://img.shields.io/github/license/zubin-li/owner-led-app-refinement-skill?style=flat-square&color=173d36">
</p>

[**下载 v1.0.0 ↗**](https://github.com/zubin-li/owner-led-app-refinement-skill/releases/download/v1.0.0/owner-led-app-refinement-1.0.0.zip)　·　[安装方法](https://github.com/zubin-li/owner-led-app-refinement-skill/blob/stable/README.zh-CN.md#安装)　·　[十个真实案例](references/cases.md)　·　[来自 Life Ledger 的开发](https://github.com/zubin-li/life-ledger-deep-review)

</div>

<img src="assets/round.zh.svg" width="100%" alt="虚构示例：主人想在今日页看到消费又不想打乱页面；助手给出一个改法、保留什么和怎么验证。">

你这边不用写代码。它会用你的语言回复。[MIT 许可](LICENSE)

## 实测表现（v1.0.0）

在 **12 道全新中英文多轮场景题**（英文 6 道、中文 6 道）× 2 次独立运行 = **每组 24 轮对话**上盲测（答题模型 `openai-codex:gpt-6-luna`；盲评裁判为不同模型家族的 `antigravity-oauth:gemini-4-neon-high`，隐藏版本并随机排列答案顺序）。完整数据与失分分析见 [v1.0.0 评测摘要](docs/eval-v1.0.md)。

| 指标 | 实测结果 |
|---|---|
| **盲评一对一胜率（对比不装技能）** | **87.5%**（21 胜 / 0 平 / 3 负） |
| **盲评一对一胜率（对比 0.9.1）** | **58.3%**（14 胜 / 1 平 / 9 负） |
| **评分项逐项通过率** | **74%**（不装）→ **77%**（0.9.1）→ **88%**（1.0.0） |
| **整题全部达标** | **8/24**（不装）→ **13/24**（0.9.1）→ **13/24**（1.0.0，与 0.9.1 持平） |
| **NVIDIA SkillEvaluator 静态质量** | **81.2/100**（B 级，9 条警告）→ **91.8/100**（A 级，0 错误，3 条警告） |

<img src="assets/before-after.zh.png" width="100%" alt="评测题 G-1 改前改后对比：不装技能时首轮未给算例并抛出 5 个追问与 4 个页面，次轮仍输出 5 字段与 3 页面；使用 v1.0.0 后首轮先给 60 元油费算例，次轮将需求落成 3 步操作并只问一个关键问题。">

## 一句话试用

装好后，试着这样说：

> 用 `owner-led-app-refinement` 帮我看看。我想在今日页看到消费，但这个页面我排了很久。先说你会怎么改，别动手。

上图就是该期待的回答：一份检查方法，不是已经测过的结论。这个例子来自真实的应用：

<img src="assets/cards.zh.png" width="100%" alt="Life Ledger 左侧是排好的今日页，右侧是供用户按需选择的组件库。">

*两张[公开演示截图](https://github.com/zubin-li/life-ledger-deep-review/tree/d53ca439051303163bb8932c5a8e63f4f99ff337/docs/images/demo-preview/zh-desktop)经裁切并排展示，使用示例数据。左边是排好的今日页，右边是消费卡该去的组件库，不是改前改后。*[案例 5 和另外九个产品决定](references/cases.md)讲了为什么要这么做。

## 安装

`owner-led-app-refinement · 1.0.0`

[下载发布包](https://github.com/zubin-li/owner-led-app-refinement-skill/releases/download/v1.0.0/owner-led-app-refinement-1.0.0.zip)，解压到 AI 工具的技能目录。文件夹应叫 `owner-led-app-refinement`，打开就能看到 `SKILL.md`。如果下载的是 GitHub 自动生成的源码包，要去掉文件夹名后面的版本或分支后缀。新开会话，按上面那句点名使用。找不到技能时，先看解压后是否多套了一层目录。

通过 **Claude Code 插件市场**一键安装：

```bash
claude plugin marketplace add zubin-li/owner-led-app-refinement-skill
claude plugin install owner-led-app-refinement@owner-led-app-refinement-skill
```

或在 Claude Code 会话内依次执行 `/plugin marketplace add zubin-li/owner-led-app-refinement-skill` 与 `/plugin install owner-led-app-refinement@owner-led-app-refinement-skill`。

使用 [Skills 命令行工具](https://skills.sh)也可以安装：

```bash
npx skills add zubin-li/owner-led-app-refinement-skill --skill owner-led-app-refinement
```

日常用它只需指令文件，包里的维护测试不必运行。它会用你的语言回复。能否自动选中取决于客户端；能否修改和验证应用取决于实际权限。

## 多说一句，改法就该变

| 你说 | 助手该怎么接 |
|---|---|
| “照片看着好挤，能不能缩小点？” | 先弄清上次看照片时哪里不方便，别把猜测当结论。 |
| “是按钮挡住脸了。顺序别改。” | 撤回缩图建议，把按钮移到照片外面，尺寸和顺序不动。 |
| “就这本相册这样。” | 除了检查这本，还要看另一本，不能把例外改成全局默认。 |

你说不清时，先给具体例子，最多问一个会改变做法的问题。你已经说清改哪里、保留什么，就不再盘问，按授权范围做事。

## 动手前，先找一个会被误伤的例子

<img src="assets/exception.zh.svg" width="100%" alt="虚构课表：隐藏所有重复项会漏掉换教室；只收起没变化的重复项就能保留例外。">

## 真实回放：分组数量对了，记录却放错了

四笔记录要**按月**整理。旧版和修复版都分成两组，只数有几组就会漏掉这个错误。

| Life Ledger 历史回放 | 第一组 | 第二组 |
|---|---|---|
| [修复前 · d5b6d76](https://github.com/zubin-li/life-ledger-deep-review/commit/d5b6d766837aec5446c223f348da1481ad9916e5) | 11 月 30 日、**12 月 1 日、6 日** | 12 月 7 日 |
| [修复后 · cfd7e5c](https://github.com/zubin-li/life-ledger-deep-review/commit/cfd7e5cb64dcdca65573e78964220f9839432384) | 11 月 30 日 | **12 月 1 日、6 日**、7 日 |

记录是虚构的，分组用的是两个历史版本的真实代码。[回放脚本](evals/replay.cjs)还用模拟存储检查了旧布局的保存与读取。它没测试界面点击，也不能证明历史上的修复是这个技能带来的。

## 和其他技能配合

这个 Skill 管的是“持续打磨”这一层。它不负责的阶段，如果装了成熟技能就交给它们，没装就做个简短版：

| 阶段 | 交给的技能 |
|---|---|
| 从想法到第一份需求 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 的 `interview-me`、`idea-refine`；[buildermethods/bm-skills](https://github.com/buildermethods/bm-skills) 的 `bm-prd-creator` |
| 评审现有界面 | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) 的 `design-critique` |
| 设计新界面 | [anthropics/skills](https://github.com/anthropics/skills) 的 `frontend-design`；[ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| 计划、写代码、查错 | [obra/superpowers](https://github.com/obra/superpowers) 的 `brainstorming`、`writing-plans`、`systematic-debugging` |
| 说“完成”前的检查 | superpowers 的 `verification-before-completion`；anthropics/skills 的 `webapp-testing`；[phuryn/product-engineering](https://github.com/phuryn/product-engineering) 的 `intended-vs-implemented` |
| 发布 | addyosmani/agent-skills 的 `shipping-and-launch`；[pwa-review-skill](https://github.com/NexFabric/pwa-review-skill) |

只在装了的情况下才用，保持自己和主人说话的方式，把它们给出的选项菜单变成一个建议。

若只是复现明确的故障、按定稿实现、翻译或安装，直接交给对应工具，不重做需求访谈。

## 评测结果与局限

**v1.0.0** 的盲评与静态质量结果见上文 **实测表现（v1.0.0）** 与 [docs/eval-v1.0.md](docs/eval-v1.0.md)。以下为保留参考的 **0.9.0 系列历史评测**。每套 12 道中英文场景题，每种配置由两个模型各答两次，另一个模型在不知道版本的情况下判分。百分比是评分项通过率，不是 App 修复率。

| 对话题组 | 不装 | 0.8.0 | 0.9.0 | 按左侧顺序，48 段中全部达标的段数 |
|---|---:|---:|---:|---|
| [A · 修订时看过的题](evals/bilingual.md) | 73% | 80% | 82% | 7、6、13 |
| B · 修订后换的新题 | 68% | 82% | 82% | 5、5、8 |

在 B 组上，0.9.0 比 0.8.0 更常给出一个明确建议（52% → 67%），但保留既有约束（93% → 77%）和说清验证依据（82% → 72%）都退步了。**0.9.1** 要求每次纠正时重读上一版决定，每项承诺都对应实际观察。改动后未在原 0.9.0 题集上重跑盲评（上文 v1.0.0 评测已在新 12 题集上包含 `0.9.1` 对照）。每套只有 12 个不同场景，样本太少，判断不了小幅差距是否稳定。

2026-12-16 的受测模型为 Gemini 4 Hydrogen 和 GPT-6 Luna，判分为 GPT-6.1 Sol。当时提供了所有参考页，实际客户端可能按需读取。另一项模拟选用测试中，每个模型均命中 36/36、误选 0/36。实际只有 24 句生成的提示，各重复三次，不是 72 道独立新题，也不是客户端实测。[评测说明](evals/README.md)提供 A 组题目和检查方法；原始对话、B 组题和模型接入脚本不随包发布。

## 方法从哪里来

提炼自 [Life Ledger](https://github.com/zubin-li/life-ledger-deep-review)（一个个人日记与记账应用）几个月的开发过程，开发者本人不写代码：把反复出现的纠正按产品决定和验收方法整理。[案例](references/cases.md)经本人同意引用了原话片段，用来说明每条规矩从哪来；它们解释方法，不证明对所有项目都有效。

借鉴的公开做法：

| 来源 | 借来做什么 |
|---|---|
| [bm-prd-creator](https://github.com/buildermethods/bm-skills)（MIT） | 给出默认方案和理由，而不是抛开放式问题 |
| [interview-me](https://github.com/addyosmani/agent-skills)（MIT） | 能猜到对方下一个答案时就停止追问 |
| [claude-for-designers](https://github.com/mshadmanrahman/claude-for-designers)（MIT） | 必测空白、出错、加载中、超长文字四种状态 |
| [gstack Design Review 与 QA](https://github.com/garrytan/gstack) | 以认可过的界面为基线；用极端数据复测原来的操作 |
| [Anthropic Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | 同题 A/B 评测 |

不捆绑任何第三方技能。

## 里面有什么

| 路径 | 什么时候读 |
|---|---|
| [`SKILL.md`](SKILL.md) | 总是：AI 加载的入口 |
| [`references/guiding.md`](references/guiding.md) | 主人说不清、没有数据或技术背景、一次提很多改动、改了主意 |
| [`references/judgement.md`](references/judgement.md) | 掂量投入、借鉴成熟产品、数据口径、设计取舍、查原因 |
| [`references/delivery.md`](references/delivery.md) | 保护认可的成果、测试、发布、其他 AI、长任务、扩展到更多平台 |
| [`references/cases.md`](references/cases.md) | 真实问题和主人的原话 |
| [`evals/`](evals/README.md) · [`scripts/check.py`](scripts/check.py) | 仅维护者 |

## 维护者

`python3 scripts/check.py` 检查结构、链接、篇幅上限、关键指令和题目配对，判断不了模型是否真的理解。[`evals/README.md`](evals/README.md) 说明判分器自检、历史回放和路由测试。只用虚构数据。

## 许可

[MIT](LICENSE)。提 issue 请用虚构例子，不要附个人记录或聊天记录。
