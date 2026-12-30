# Release 0.1.0 - immutable release note

First packaged release of verified-agent-portfolio, prepared locally
2026-12-30. Not yet published anywhere; publication is a separate,
human-approved step.

Immutability contract (Kit Standard v1, Versions): a published release
never changes and carries a digest over its files; the same files always
give the same digest. Any change after publication - wording, template,
checker - ships as a new release number: patch for fixes/wording, minor
for new skills/workflows/settings, major for removed/renamed skills,
workflows or settings, or new effects. o11 refuses a release number it
has seen before for this kit.

Effects declared in 0.1.0: read, write, publish. Adding send or spend
in a later release is a major-version change by the standard's rule,
and this kit's design intent is that it never happens: the checker is
offline, publishing is human-approved, money never moves here.

Contents: kit.md; skills/verified-portfolio (SKILL.md, references/
ledger-fields.md, references/user-layer.md, templates/
portfolio-template.md, templates/ledger.csv, scripts/check_ledger.py);
visuals/1.png; this note.

Specimen: https://github.com/jolly-spark/portfolio (README template
section 7, ledger.csv/json, 14 rows, native sum 1,037,630).
