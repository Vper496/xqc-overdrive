<p align="center"><a href="https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/XQC-Overdrive-EN.mp4"><img src="assets/intro.gif" width="800" alt="XQC Overdrive · 跨界找答案，动手验结果"></a></p>

# XQC Overdrive

**Two skills for Codex. Search outside your field. Test the idea in yours.**

[观看 24 秒短片](https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/XQC-Overdrive-EN.mp4) · [下载双技能包](https://github.com/Vper496/xqc-overdrive/releases/download/v1.1.0/xqc-overdrive-skills.zip) · [English](README.md) · [MIT](LICENSE)

**机器人什么时候落脚，为什么要去音乐软件里找答案？**

因为鼓点和落脚都藏在信号突然变化的瞬间。搜“机器人”容易错过音乐工程师用来找鼓点的方法。把问题换成“怎么找出变化开始的那一刻”，搜索范围就打开了。

| 技能 | 它替你做什么 | 什么时候单独用 |
| --- | --- | --- |
| [XQC Swarm GitHub](skills/xqc-swarm-github/SKILL.md) | 从项目瓶颈提取可跨界的机制，搜公开仓库，按 ID 去重，追到具体源码 | 想找别的行业怎么解决同一难题 |
| [XQC Everything](skills/xqc-everything/SKILL.md) | 读懂上下文，补上你没点名的专业细节，按实际使用方式反复验证 | 已有方向，想把手里的工作做透 |

## 装一次，按需组合

把下面这句发给 Codex。也可以下载双技能包，将压缩包内两个技能目录放入 `~/.codex/skills/`，如有同名目录先核对。重启 Codex 后在新会话使用。

```text
用 $skill-installer 从 Vper496/xqc-overdrive 的 v1.1.0 安装 skills/xqc-swarm-github 和 skills/xqc-everything。
```

**先试小样。** 在项目里说出你关心的那个问题。

```text
$xqc-swarm-github 从当前项目最常见的一次失败出发，跨两个专业各搜一页。
找一个值得借鉴的方法，给我固定版本源码和可能失效的条件。
$xqc-everything 把它做成独立对照实验。保留原方案，告诉我多解决了什么，又损失了什么。
```

Everything 单独使用无需采集。Swarm 完整模式以至少 **10,000 个去重、有匹配证据的公开仓库** 为目标，按项目生成多轮查询。它会占用时间和 GitHub 配额。可直接指定页数或预算。采集、元数据初筛、源码核查、实际运行和接入分开计数。授权并支持委派时仅用一名研究员，否则顺序执行。

## 跑一遍短片里的实验

Python 3.10+。采集另需 [GitHub CLI](https://cli.github.com/) 且已登录。只跑合成实验无需联网。以下命令在仓库根目录执行。

```sh
python skills/xqc-swarm-github/scripts/swarm.py runs/onset --plan demo/plan.json
python demo/contact.py
```

**第一步，搜。** 两条起音检测查询分别返回 57 和 28 条，11 个交叉命中，合计 **74 个唯一仓库**。[查询计划](demo/plan.json) · [本次 ID 与查询对应表](demo/hits.tsv)。这是一次小样，GitHub 排序会变。重复命令续跑，换新目录重新搜。只使用自己核过的查询计划和正则，不发送项目私有内容。

**第二步，借。** [这段音乐起音检测实现](https://github.com/jesse-scam/algorithmic-beat-mapping-unity/blob/3c50c75e4d39bd6d1e68be7fedf22cf7a9ef8d3e/Assets/Lib/Internal/SpectralFluxAnalyzer.cs#L56-L112)提供了局部阈值的思路。实时检测不能等未来的采样点，所以[演示](demo/contact.py)用过去 32 个样本的中位数加偏移量，独立实现一个简化版本。

**第三步，找代价。** 两档噪声基线，10 个随机种子，每次 8 个单点脉冲。两种方法共用 20 个采样点的触发间隔，只算精确命中。

| 检测方法 | 命中 | 误报 |
| --- | ---: | ---: |
| 固定阈值 0.65 | 40 / 80 | 0 |
| 滚动中位数 + 0.20 | 80 / 80 | 10 |

滚动阈值找回了弱信号，也把每次基线跳变误判为一次落脚。下一步该测的是如何区分持续变化与短促冲击。这里刻意构造了基线变化，未优化阈值，没有使用机器人实测数据，不能推断真机收益。

欢迎提交跨界案例。写清原问题、跨到了哪个领域、对应源码和失败条件，尤其欢迎结论不成立的实验。

独立社区项目，与主播 xQc、OpenAI 和 GitHub 均无官方关联或背书。
