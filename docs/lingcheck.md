# lingcheck

[English summary](#english-summary) · [源文件](../skills/linguistics-writing/scripts/lingcheck.py) · [测试](../tests/test_lingcheck.py)

脚本读取指定文件并把候选问题打印到终端。不写回原稿，不联网，不执行输入中的代码、宏或外部引用。报告可能包含文件路径、标题和检索词，分享前请检查。

## 试跑

以下命令从仓库根目录执行，适用于 macOS 或其他有 Python 3.9+ 的终端。

~~~sh
python3 skills/linguistics-writing/scripts/lingcheck.py examples/before.md
python3 skills/linguistics-writing/scripts/lingcheck.py examples/after.md --before examples/before.md --keep '🙂'
python3 skills/linguistics-writing/scripts/lingcheck.py examples/changed.md --before examples/before.md --keep '🙂' --json
~~~

[初稿](../examples/before.md)会提示两处措辞。[正常改稿](../examples/after.md)中两条例句均保留，且无相应措辞。[故意改坏的版本](../examples/changed.md)有两个实质问题。文中引用了不存在的例 `(1c)`，例 `(1b)` 的表情丢失。报告中的四条线索分别定位找不到的编号、旧例句行、新例句行和表情计数变化。线索条数不能当作错误数。

## 可用选项

| 参数 | 用途 |
| --- | --- |
| `--before old.docx` | 将位置参数所指的新稿与旧稿比较。识别出的例句行按原文及重复次数比较，单纯改变段落位置不算丢失。 |
| `--term 'speaker commitment'` | 按行检索字面字符串，忽略大小写。可重复指定。用来找术语出现在哪里。 |
| `--keep 'H* H-H%'` | 区分大小写，检查指定字符串是否存在、两版次数是否相同。可重复指定，适用于特殊符号或一段需原样保留的文字。 |
| `--numbers` | 列出数字的表面形式，比较时报告次数变化。会包含例号和年份。 |
| `--json` | 输出结构化报告，包含识别到的编号、位置、检查范围和候选问题。 |
| `--strict` | 找到候选项时返回退出码 1。默认正常完成返回 0，输入或命令错误通常返回 2。 |

## 阅读报告

- `unresolved-example`、`duplicate-example` 标出有待核实的例号。行首的 `(1)`、`(1a)`、`(1) a.`、`（1）` 等被视为可能的例句。数字限 1–999，后缀限单个小写英文字母。范围主要检查两端。带括号的统计量和行首转述可能误报。
- `unresolved-label`、`duplicate-label` 针对单个 TeX 文件中的常见命令，如 `\label`、`\ref`、`\cref`。不读取 `\input` 指定的其他文件。多行命令、宏生成的编号和逐字环境需要人工检查。
- `data-line-before`、`data-line-after`、`data-order` 标出已识别的例句行差异。换行、缩进和编号变化也可能触发。未编号的续行、自由翻译、转写层和复杂标注请配合 `--keep` 检查。
- `review-wording` 和 `editorial-query` 仅提示需要回看的短语和编辑标记。引语中的措辞未必需要改。`literal-count`、`literal-absent` 和 `number-count` 记录字面变化。数值位置互换、单位改变和指称变化都可能保持总次数不变。

## 输入限制

- UTF-8 的 `.md`、`.markdown`、`.txt`、`.tex` 文件显示行号。DOCX 的 `document:p12` 表示正文 XML 中的第 12 个段落，包含表格中的段落。`footnotes`、`endnotes` 各自编号。位置与 Word 页码无关。
- DOCX 读取常见 WordprocessingML 文本、分行与表格。自动编号、动态域、跨段落的完整修订状态、格式、文本框和图像需要回到 Word 核实。脚本不处理 PDF。纯文本文件和 DOCX 每个读取的 XML 部件各限 32 MiB。
- 字面检索不跨行，不做 Unicode 归一化。可见形式相近的不同符号可能会有不同结果。需要检查全部例句时，仍要对读两个版本。

## English summary

Run `python3 skills/linguistics-writing/scripts/lingcheck.py --help`. Use the new draft as the positional file and `--before` for the old one. The optional script reads local DOCX or UTF-8 text, Markdown and TeX. It never edits the manuscript. Review example references and TeX labels, locate terms with `--term`, compare case-sensitive strings with `--keep` and index numeric strings with `--numbers`. The example commands above produce two wording candidates, zero candidates, and four signals for two intentional problems, respectively.

The parser uses line-level conventions, explicit example numbers and a single TeX source. It cannot evaluate macros, Word fields, formatting, unnumbered continuations, reference support or linguistic analyses. Verify every hit against the source. Equal counts can hide a change of meaning. Reports include headings and paths, so treat them as manuscript material.
