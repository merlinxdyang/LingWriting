# LingWriting

**面向中英文语言学论文的写作助手**　[English](README.en.md) · [试写示例](examples/writing.md) · [原版分析与改写依据](docs/adaptation.md) · [MIT](LICENSE)

语料中的零例能否支持句法禁令？听者的判断能否说明说话人的意图？两种分析都能解释例（3），读者为什么还需要读例（4）？

LingWriting 从这样的问题入手，帮助作者组织论证、写出可直接使用的论文段落，并在修改说明中交代每一处重要的推论变化。适用于理论语言学、描述研究、语用与互动、语料库和实验论文，也适用于综述与返修。

## 看一次改写

以下为教学用假设材料。

> **原文**　遗憾的是，我们仅考察了一种方言。在 54 个间接问句中没有发现 Q，这证明 Q 不能出现在任何嵌入句中。

> **改写**　在所考察的方言中，54 个间接问句均未出现 Q。这一分布提出了一个问题。间接问句的结构是否排斥 Q，抑或 Q 的出现取决于语境中能否确定其指向的受话人？

**修改说明**　首句的“遗憾的是”可以删去，方言范围必须保留。第二句从一类问句推到了所有嵌入句，又将语料中的缺失解释为语法禁令。改写把结构限制作为待检验的解释。受话人条件是新增的研究假设，需要作者确认。若任务限定为忠实翻译或校对，正文保留原判断，说明单列。

## 安装

从 GitHub 安装本项目中的单个 skill。运行命令后按提示选择目标应用。

~~~sh
npx skills add merlinxdyang/LingWriting --skill linguistics-writing
~~~

也可以[下载完整仓库](https://github.com/merlinxdyang/LingWriting/archive/refs/heads/main.zip)，解压后将 [skills/linguistics-writing](skills/linguistics-writing) 整个目录复制到目标位置。保留其中的 `references/`、`scripts/` 和 `agents/`。已有同名目录时先比较版本。选择一种安装方式即可。

| 应用 | 当前项目中的目录 | 手动调用 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/linguistics-writing/` | `$linguistics-writing` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/linguistics-writing/` | `/linguistics-writing` |

以上调用方式适用于独立安装。插件方式可能带有命名空间。主规则和指南均为文本，可独立使用。可选的文件检查脚本需要 Python 3.9 或更新版本，使用标准库。

## 三个可以直接使用的请求

**构思理论论文**

> $linguistics-writing 根据所附语境和例（1）至（6），找出两个分析预测不同的地方。给出英文标题和两段引言。若现有材料无法区分它们，请另列最有信息量的对照，标清哪些是新建议。

**修改中文论文**

> $linguistics-writing 重写讨论部分，保留所有有实质意义的限定语。分清形式的规约意义、语境中的解释和会话参与者采取的行动。先给可粘贴的正文，再逐处说明防御性措辞和推论变化。

**处理审稿意见**

> $linguistics-writing 对照修改稿和两位审稿人的意见，给出英文逐条回复。只把已经核实的改动写成完成时。未解决的判断、页码和引文问题另列中文清单。

## 工作方式

[SKILL.md](skills/linguistics-writing/SKILL.md) 负责选择任务。按需读取下列指南。

| 指南 | 要解决的问题 |
| --- | --- |
| [理论论证](skills/linguistics-writing/references/argument.md) | 语序能否说明层级？两种读法在哪种情境下才能区分？ |
| [证据与推论](skills/linguistics-writing/references/evidence.md) | 分布、评分和后续话轮分别能回答什么问题？ |
| [例句与转写](skills/linguistics-writing/references/examples.md) | 改稿后如何保留可接受度标记、语素切分、韵律和话轮信息？ |
| [论文结构](skills/linguistics-writing/references/manuscript.md) | 不同类型的论文如何从最有解释力的事实展开？ |
| [中英文编辑](skills/linguistics-writing/references/style.md) | 哪些自我削弱的措辞可以删，哪些限定语必须留下？ |
| [文献核查](skills/linguistics-writing/references/sources.md) | 文献是否存在？哪段文字支持哪一项论断？ |
| [作者返修](skills/linguistics-writing/references/revision.md) | 回复信中的每项承诺能否在改稿中找到？ |

## 用附带文件试跑

在仓库根目录运行。第一条命令比较正常改稿。第二条使用刻意改坏的版本，其中例号指向不存在的 `(1c)`，例 `(1b)` 还丢失了 🙂。

~~~sh
python3 skills/linguistics-writing/scripts/lingcheck.py examples/after.md --before examples/before.md --keep '🙂'
python3 skills/linguistics-writing/scripts/lingcheck.py examples/changed.md --before examples/before.md --keep '🙂'
python3 -m unittest discover -s tests -v
~~~

脚本只读本地文件，可处理 DOCX、TeX、Markdown 和纯文本。它给出需要复核的位置。语法判断、引文支撑强度和理论解释需要结合原文判断。参见[检查范围与常见误报](docs/lingcheck.md)。

## 来源与许可

本项目改编自 David Sosa-Trejo 的 [Scientific Writing Skills](https://github.com/dvdsosa/scientific-writing-skills)，沿用 [MIT 许可](LICENSE)。语言学指南、例子和脚本为本项目编写。详见 [NOTICE](NOTICE) 和 [CITATION.cff](CITATION.cff)。
