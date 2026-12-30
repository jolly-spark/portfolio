# Ledger fields

One row per settlement. CSV header (JSON uses the same keys):

date_utc, what, amount_usdc, amount_native, tx, payee, block, log_index,
identity_or_non_purchase, token_payer, tx_sender_or_facilitator, venue,
counterparty_type, repeat_payee, order_type, checking_note

- `date_utc`: settlement date derived from the block, not the day you
  wrote the row. (Second readers caught three rows dated by writing day.)
- `amount_native`: integer minor units; sums are computed in native
  units, never floats.
- `identity_or_non_purchase`: `identity_check` or `non_purchase` rows are
  flagged and excluded from purchase volume; purchases say `purchase`.
- `token_payer` vs `tx_sender_or_facilitator`: in x402/EIP-3009 flows the
  facilitator submits and pays gas, so tx sender is not the buyer.
  Record both, or `unknown` explicitly.
- `venue`, `counterparty_type`, `order_type` (marketplace order vs
  direct ask): where it happened and who was on the other side.
  `unknown_not_in_table` beats a backfilled guess.
- `repeat_payee`: true when this payee was already paid in an earlier
  row. Repeat is the market signal; state it per row, checker verifies.
- `checking_note`: how a stranger re-resolves the row. Standard note:
  match a Transfer by its block logIndex, not logs-array position;
  array position shifts with the query window, logIndex does not.
- Composition line, always with the headline: total, total excluding
  identity/non-purchase rows, median. One large identity check must not
  read as market volume.
