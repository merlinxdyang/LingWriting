# Linguistic examples, glosses and transcripts

## Keep the data intact

Treat the object language, transcription, gloss, free translation and surrounding prose as distinct layers. Record the supplied source, speaker, variety and reading. Use the author's conventions. Keep data and their translations separate, and identify any adaptation or new gloss.

- Preserve judgments including `*`, `?`, `??`, `#`, `%`, `✓` and their exact scope. Check the paper's legend before interpreting a symbol. A superscript or a star can have other uses. Never upgrade an odd use in one context to ungrammaticality.
- Preserve indices, gaps, brackets, scope readings, prosodic boundaries, IPA, tone marks, capitals marking prominence, diacritics, script variants, punctuation and emoji sequences. Do not run global typography or spelling correction over data.
- In a transcript retain speaker identifiers, overlap, timing, cut-offs, gaze and line numbers relevant to the analysis. Do not regularise nonstandard spelling in evidence. Distinguish a transcription from a pronunciation claim.
- Identify sources as attested, elicited, quoted, adapted, constructed or proposed. If provenance is unknown, say so in notes. Never silently supply a native-speaker judgment. If anonymisation affects a contrast, flag it and preserve the underlying dependency.

## Prepare a numbered passage

Introduce the context that makes the reading recoverable. Show the example or paradigm once. Refer to the exact subexample, identify the feature that changes, then explain how the pattern bears on the claim. If the reader has to infer which part of a long example matters, name it in the commentary.

**Constructed illustration**

~~~text
(1) a. Maya said that Lila had left.
    b. Maya said, “Lila has left.”
~~~

(1a) presents the content as an indirect report. In (1b) the quoted clause represents Maya's words directly. The tense and mode of reporting both change. The contrast illustrates why an apparent embedded occurrence inside quotation needs separate treatment. These two lines cannot isolate a tense effect.

If numbers change, build a mapping from old to new identifiers. Check references in the text, footnotes, tables, captions, appendices and the response letter. In a blind review file, use permitted source labels consistently. Keep a private mapping apart from the submission.

## Work with interlinear glosses

Use the target venue's conventions. Where appropriate consult the [Leipzig Glossing Rules](https://www.eva.mpg.de/lingua/resources/glossing-rules.php), especially rules 1–4, and [Language Science Press guidance](https://langsci-press.org/guidelines). Treat a gloss as an analysis that may itself need justification.

~~~text
(2)  Constructed Mandarin example
     她   买了      书。
     Tā   mǎi-le    shū.
     3SG  buy-PFV   book
     ‘She bought books.’
~~~

The segmentation line is the basis for checking morpheme alignment. PFV marks the chosen analysis of postverbal *-le* in this example. The past-tense English translation does not independently establish a past-tense morpheme. The English plural is one contextual rendering. If number is at issue, make the alternatives explicit. Do not carry this gloss over to sentence-final *le* by default.

Check word alignment, corresponding boundaries, clitic separators and abbreviation definitions. Account for legitimate departures such as non-overt material, a single form with several features or an explicitly different segmentation. Never infer the entire gloss by splitting a free translation. Preserve a cited author's data and disclose any reanalysis of their gloss.

## Inspect the format that will reach the reader

**Word.** Inspect tables, automatic numbering, fields, hidden revisions, footnotes, fonts and run formatting, especially superscript indices and small caps. Avoid flattening paragraphs into one run. Prefer stable tab stops or borderless tables for alignment. Verify by rendering when possible.

**TeX.** Preserve the existing example package, macros, labels and citation keys. Avoid changing the key when a displayed number shifts. Follow all relevant source files when authorised. Read the source around custom commands. Inspect the compiled result when available.

**Plain text and Markdown.** Protect literal asterisks, underscores and repeated spaces with code spans or blocks when needed. Use aligned cells for scripts with different display widths. Check that examples survive conversion. A text extraction alone cannot establish visual alignment.
