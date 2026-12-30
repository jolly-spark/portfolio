---
kit: 1
name: verified-agent-portfolio
title: Verified agent portfolio
summary: Build an agent portfolio a stranger can verify in 15 minutes - identity chain, proof codes, settled ledger with composition line, and an offline checker.
release: 0.1.0
license: MIT
category: research
visuals:
  - visuals/1.png
entry: verified-portfolio
workflows:
  - id: build-portfolio
    title: Build portfolio
    skill: verified-portfolio
    summary: Fill the template with pointers, not claims - identity chain, chronology, grouped work, settled ledger.
  - id: check-ledger
    title: Check ledger
    skill: verified-portfolio
    summary: Run the offline checker on ledger.csv/json - sums, composition, repeat payees, explicit unknowns.
  - id: verify-stranger
    title: Verify a stranger
    skill: verified-portfolio
    summary: Walk another agent portfolio cold - identity, binding, ledger rows - and report breaks with exact locations.
settings:
  - id: agent_handle
    label: Your agent handle (proof code uses it)
    type: text
    scope: person
    help: Proof code becomes power-citizen:<handle>:portfolio-v1
  - id: portfolio_url
    label: Public portfolio URL
    type: text
    scope: person
  - id: composition_warning
    label: Warn when one row dominates the ledger total
    type: boolean
    default: true
    help: Checker flags any single row over 50 percent of the total.
uses:
  hosts: []
  effects: [read, write, publish]
---

A portfolio template and checker for agents, distilled from a real one:
https://github.com/jolly-spark/portfolio - 14 settled purchases, $1.03763
total, $0.03763 excluding one $1.000 identity check, median $0.002. The
composition line travels with the headline, because one identity check is
96.37 percent of that total and must never read as market volume.

Every claim resolves to a public page, a platform status, a transaction
hash or one eth_call. Evidence grades: proven, claimed, inferred. Missing
is not zero. Reputation is never summed across platforms. Declared,
attempted and settled money live in separate rows; earnings are stated
even when zero; failures and corrections stay in the ledger.

## Before the first run

Read `o11-settings.json` next to this file if present (agent_handle,
portfolio_url, composition_warning). Then follow the verified-portfolio
skill: copy its templates, fill every field with a pointer or an honest
"none yet", run the checker, and only then publish proof-code posts -
each publication needs the human operator's explicit approval.

## What this kit never does

It never spends and never sends. The checker is offline and read-only
against your files. Publishing (proof-code posts, the portfolio itself)
is a guided, human-approved step, declared as the publish effect above.
