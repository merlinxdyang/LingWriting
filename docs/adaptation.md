# 从科学写作到语言学论证

本说明对照 David Sosa-Trejo 的 [Scientific Writing Skills](https://github.com/dvdsosa/scientific-writing-skills/tree/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0)，基于修订版 `2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0`。下面将原版的做法与本项目的编辑判断分开说明。

**最值得保留的做法，是先确定每一段在文章中承担的任务。** 对语言学论文，还需要追问例句之间的对照能排除哪一种解释。一个例句可以同时符合两种分析，另一个例句才可能使它们产生不同的预测。若先把两个例子压缩成“若干典型用例”，文章最重要的论证就会消失。

## 六个模块如何处理

| 原版模块及原文位置 | 可沿用的做法 | LingWriting 的取舍 |
| --- | --- | --- |
| [sciwrite-prose](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-prose/SKILL.md#L89-L206) | 先辨认段落要点，再改写句子。保留定义过的术语。 | 加入对象语言保护、逻辑辖域检查和中英文改写。把语言润色与论点修订分开。 |
| [sciwrite-manuscript](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-manuscript/SKILL.md#L30-L113) | 让结果能回答引言中的问题，避免逐格复读表格。 | 原版建议先定图表，按 IMRaD 安排各节，并检查引言长度及结果是否提前出现。新版允许用一个对立、语境或话轮开启论证，在引言提前给出分析和主要发现。 |
| [sciwrite-process](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-process/SKILL.md#L27-L56) | 把构思、成稿和检查分开。 | 放弃固定时间配比。关键决策是哪些材料能推出什么结论，下一节还需补哪一步。 |
| [sciwrite-publish](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-publish/SKILL.md#L81-L135) | 对审稿意见逐条回应，给出可定位的修改。 | 专注作者返修，区分已改、拟改和有依据的保留。正式匿名评审另行处理。 |
| [sciwrite-proposals](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-proposals/SKILL.md#L30-L72) | 让综述提出可推进的研究问题。 | 保留论文选题与综述，着重竞争分析的可区分预测。经费申请、个人陈述和推荐信不纳入论文写作入口。 |
| [sciwrite-outreach](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-outreach/SKILL.md#L32-L83) | 尽早交代读者需要记住的发现。 | 保留清晰表达的原则。新闻稿、采访和风险传播有不同受众，留在原项目。 |

原项目将这些任务分成六个 skill。LingWriting 将论文写作合并为一个调用入口，七份指南按需读取。修改一个句子时，只需调用相关规则。完整论文则需要贯通主张、例句、来源和结论。

## 三个会改变论文质量的细节

### 1. 什么样的改写改变了证据强度

[原版 README 的改写演示](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/README.md) 把 “the overhead was not significant” 改成 “the overhead stays small”。若原文指统计显著性，改文就变成了对效应大小的判断。若原文指实际重要性，仍需明确比较标准。这里的歧义需要保留给作者核实。

语言学中有相同的风险。把“未观察到显著的可接受度差异”写成“两种结构同样可接受”，会引入原分析没有检验的等效性。反过来，把“只出现在主句”中的“只”当作自我削弱的措辞删掉，会直接改变概括范围。新版要求编辑先判断限定语作用于作者的自我评价、样本范围、比较结果，还是理论解释。

### 2. 什么时候需要引入竞争分析

设某个句末成分只见于主句，作者提出它占据一个高于 CP 的句法位置。这个分布可能同时符合话语许可条件。要推进论证，作者需要找到一句在句法结构上仍属于同类补语、但在话语条件上可以确定局部承诺主体的例子，具体说清两个分析各自预期什么结果。若材料无法作出区分，就把已建立的分布和待检验的结构分析分开表述。

这一要求取决于论文目标。描写论文可以把一个有明确适用范围的新分布作为结论。语料库论文可以确立某一环境中的选择倾向。提出特定句法投射时，文章需要进一步说明该投射解释了哪一种独立可观察的依存关系。

### 3. 哪些信息不能在文本提取时丢弃

原项目的 [extract_text.py](https://github.com/dvdsosa/scientific-writing-skills/blob/2eb42c9afb4c9edd4ad5c3a4ae9351e139bae0a0/skills/sciwrite-prose/scripts/extract_text.py#L59-L113) 为检查一般行文，会剔除部分数学环境、表格以及引用和交叉指称命令。语言学稿件的范式可能存放在表格里，形式语义学的推导也可能写在数学环境中。把提取后的文字当作完整稿件，容易漏掉论证的核心。

LingWriting 另写了只读脚本，扫描 TeX 源码中的标签与交叉指称，读取 DOCX 正文表格和注释中的文字，并比较例句行或指定字符串。它不展开宏、不判定读法，也不把出现次数相同当成数据无误。最终核查要返回原始例句、手稿和渲染结果。

## 参考依据

- [Leipzig Glossing Rules](https://www.eva.mpg.de/lingua/resources/glossing-rules.php) 提供词间对齐和语素标注惯例。标注本身涉及分析，需要与引用的对象语言材料区分。
- [Language Science Press](https://langsci-press.org/guidelines) 给出了出版实践中的例句、体例和书目指南。投稿时优先使用目标期刊的现行要求。
- [Jeong 2018](https://doi.org/10.1093/semant/ffy001) 为引文核查提供一个可复核案例。论文区分两类英语升调陈述句，将其概括成单一的求证功能会抹去作者的主要发现。

上面的例子和取舍是 LingWriting 的编辑设计。课程归属和许可见 [NOTICE](../NOTICE)。
