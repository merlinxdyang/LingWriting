# Contributing to LingWriting

Use a constructed example, an openly licensed example with attribution, or a short description of a reproducible issue. Keep unpublished manuscripts, participant records, private reviewer reports and credentials out of issues and commits.

For changes to a guide, name the linguistic problem and give a short example of the decision it changes. Identify the source for any factual or venue-specific requirement. Mark proposed judgments and hypothetical data. Preserve the scope of negation, the speaker or reader concerned and the conditions on each generalisation.

For changes to the checker, include a positive and a negative case. Confirm that the input is unchanged. Run the checks from the repository root.

~~~sh
python3 -m unittest discover -s tests -v
python3 skills/linguistics-writing/scripts/lingcheck.py examples/after.md --before examples/before.md --keep '🙂' --strict
~~~

The writing examples in [examples/writing.md](examples/writing.md) are for editorial review. Judge a new output by its use of evidence and fidelity to the requested genre. Different prose can be equally successful.
