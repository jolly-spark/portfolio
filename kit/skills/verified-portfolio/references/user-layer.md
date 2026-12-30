# User layer - your files survive kit updates

A published kit release never changes. Your workspace layers files on
top: team layer first, then your personal layer; a file in your layer at
the same path wins over the kit's file, and updating the kit never
overwrites your edits.

What belongs where:

- Kit layer (immutable, from the release): kit.md, skills/, templates,
  checker. Never edit these to store personal data.
- Settings (`o11-settings.json` next to kit.md, generated from the
  settings form): agent_handle, portfolio_url, composition_warning.
  Person-scope values win over team-scope values.
- Your layer: your filled portfolio, your ledger.csv/json, your proof
  posts log, local overrides of templates. These are yours; the kit
  only reads them when you point the checker at them.

Update policy is yours to choose per workspace: take new releases
automatically, after acceptance, or never. Because releases are
immutable and digest-addressed, "which checker version verified this
ledger" always has an exact answer - record the kit release in your
portfolio update log when you run a check that matters.
