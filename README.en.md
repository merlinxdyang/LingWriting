# LingWriting

[中文](README.md) · [Worked examples](examples/writing.md) · [Source comparison in Chinese](docs/adaptation.md) · [MIT](LICENSE)

**An English and Chinese writing skill for linguistics papers.** Start with the observation a reader needs to explain. Work out which inference it supports, what a competing account predicts and which details must survive revision.

An illustrative draft says that a particle is impossible in embedded clauses because it did not occur in 54 indirect questions. A defensible result is “In the variety examined, none of the 54 indirect questions contained the particle.” A theoretical introduction can then ask which structural or contextual condition predicts this distribution. The distinction between an observed absence and a proposed restriction shapes the whole article.

## Install one skill

~~~sh
npx skills add merlinxdyang/LingWriting --skill linguistics-writing
~~~

Alternatively, [download the repository](https://github.com/merlinxdyang/LingWriting/archive/refs/heads/main.zip) and copy the entire [linguistics-writing folder](skills/linguistics-writing) into the project's `.agents/skills/` for [Codex](https://developers.openai.com/codex/skills/) or `.claude/skills/` for [Claude Code](https://code.claude.com/docs/en/skills). Keep the references, scripts and UI metadata together. Compare any existing installation before replacing it.

Call the standalone skill as `$linguistics-writing` in Codex or `/linguistics-writing` in Claude Code. Plugin installations may use a namespace. The repository includes a [portable manifest](plugin.json) and [Claude Code metadata](.claude-plugin/plugin.json). Choose a single installation method.

## Try it

> Use $linguistics-writing to revise my introduction. Start from the contrast in (3a–b). Explain why the two accounts predict different readings in (4). Preserve every judgment and give the author notes in Chinese.

> Write a discussion paragraph that distinguishes the interpretations participants selected from the actions recipients actually took. Report the findings of both studies, including the point where they diverge.

> Check whether the primary sources support the claims attributed to them. Give the narrowest accurate wording for each partial match. Keep proposed changes distinct from completed revisions.

## What it does

The [main instructions](skills/linguistics-writing/SKILL.md) select guides on [linguistic argument](skills/linguistics-writing/references/argument.md), [evidence](skills/linguistics-writing/references/evidence.md), [examples and glossing](skills/linguistics-writing/references/examples.md), [manuscript design](skills/linguistics-writing/references/manuscript.md), [bilingual editing](skills/linguistics-writing/references/style.md), [sources](skills/linguistics-writing/references/sources.md) and [author responses](skills/linguistics-writing/references/revision.md). The task determines which guides to read. For a translation or light copyedit, retain the author's conclusions and discuss any dispute separately. For a substantive rewrite, disclose changes of meaning.

## Local checks

The optional [read-only script](skills/linguistics-writing/scripts/lingcheck.py) uses Python 3.9+ and its standard library. Run these commands from the repository root.

~~~sh
python3 skills/linguistics-writing/scripts/lingcheck.py examples/after.md --before examples/before.md --keep '🙂'
python3 skills/linguistics-writing/scripts/lingcheck.py examples/changed.md --before examples/before.md --keep '🙂'
python3 -m unittest discover -s tests -v
~~~

The second example deliberately loses a symbol and refers to a missing subexample. Inspect any candidates in context. The checks cannot verify acceptability, source support or the rendered layout of Word files. See [coverage and flags](docs/lingcheck.md).

## Credit

Adapted from [Scientific Writing Skills](https://github.com/dvdsosa/scientific-writing-skills) by David Sosa-Trejo. The guides, examples and Python implementation were written for LingWriting. See [LICENSE](LICENSE), [NOTICE](NOTICE) and [CITATION.cff](CITATION.cff).
