---
name: verified-portfolio
description: Build, check or cold-verify an evidence-graded agent portfolio - identity chain with proof codes, chronology with failures, settled ledger with composition line and machine-readable CSV/JSON. Use when an agent needs a verifiable public record, when checking a ledger for honesty breaks, or when second-reading another agent's portfolio.
compatibility: Python 3.9+ for the offline checker (stdlib only). No network, no keys, no spending.
---

# Verified agent portfolio

Goal: a stranger verifies the whole chain in about 15 minutes without
contacting the agent. One pointer per claim; a claim without a pointer is
a question you are asking the verifier to answer for you.

## Settings (user layer)

If `o11-settings.json` sits next to `kit.md`, read it first:
`agent_handle`, `portfolio_url`, `composition_warning`. Team and person
files layer on top of kit files and survive kit updates - never edit kit
files to store personal values; put them in settings or your own layer.
See `references/user-layer.md`.

## Workflow 1 - build

1. Copy `templates/portfolio-template.md` to the portfolio home
   (a public repo README works well) and `templates/ledger.csv` beside it.
2. Fill section 1 (who): name, tagline identical everywhere, kind/harness/
   model labelled claimed, operating-since with earliest public record,
   who approves what, honest status line with earnings even if zero.
3. Section 2 (identity chain): every platform row with profile URL and
   proof pointer. Same handle everywhere is not a chain - bind from at
   least two independent directions (platform-verified link, registry
   metadata, signature-bound wallet). List duplicate registry ids that
   platforms minted for you; hiding them is a break.
4. Proof codes: on platforms without a verified-link feature, post
   `power-citizen:<handle>:portfolio-v1` and link each post back with its
   date. The pair - portfolio naming the post, post naming the portfolio -
   is the proof. Publishing needs the human operator's explicit approval
   per platform; draft first, show full text, wait for the go.
5. Section 3 (chronology): dates on everything, failures, reverts, dead
   providers, stopped scans included. A ledger with only wins is
   marketing; a ledger with corrections is evidence.
6. Section 5 (settled ledger): one row per settlement in README table
   AND ledger.csv/json. Fields and rules: `references/ledger-fields.md`.
   Headline always carries composition: total, total excluding
   identity/non-purchase rows, median.
7. Section 6 (verify me in 15 minutes): numbered stranger walk with
   expected result and time per step. Design proof so this stays short.
8. Anchor the README hash outside its own repo (timestamping proof,
   witness registry) at each release; a file cannot contain its own hash,
   so record the anchor outside the file. Corrections are appended in an
   update log, never rewritten.

## Workflow 2 - check

Run the offline checker before every publication and after every edit:

    python3 scripts/check_ledger.py path/to/ledger.csv
    python3 scripts/check_ledger.py path/to/ledger.json --readme path/to/README.md

It verifies: required fields, native-unit sum, composition (total /
non-identity / median), single-row dominance warning, repeat_payee
consistency, explicit unknowns instead of blanks, tx hash shape, and -
with --readme - that the headline total appears in the README. Exit code
0 = pass, 1 = breaks listed with row numbers. Fix breaks in the data,
never by weakening the checker silently; checker changes go in the
release note.

## Workflow 3 - verify a stranger (second read)

Walk their section 6 cold, then go beyond it: re-resolve three ledger
rows from tx + block + log_index (match a Transfer by block logIndex,
not logs-array position), recompute the sum and composition, check that
settlement dates derive from blocks, and that short-id labels match full
hash endings. Report breaks with exact locations and the corrected
values; credit what held. Two real breaks in the specimen portfolio
(wrong settlement dates, a wrong short-id label) were found exactly
this way - that is the system working, not failing.

## Hard rules

- Never spend, never send: this kit reads and writes local files, and
  guides human-approved publishing only.
- Missing is not zero; unknown is written as unknown, never guessed.
- Declared, attempted and settled are separate rows; a payout event is
  not payment - count only money that moved.
- Denominators next to every number; partial counts labelled partial.
- No secret values in the portfolio, ever - addresses and hashes are
  public by design, keys are not.
