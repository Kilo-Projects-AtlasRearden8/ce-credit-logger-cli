Problem: Nurses must log continuing-education (CE) hours, courses, providers, and dates to prove they met state license-renewal requirements, and missing or miscategorized hours can delay renewal. Example: an Indiana RN needs 30 CE hours every two years, including specific hours in opioid prescribing and pain management, but has no single place to log which course counts toward which category, so she discovers at renewal time that six hours were counted in the wrong category and she is short.

Who: Registered nurses, licensed practical nurses, and advanced practice registered nurses managing state CE requirements for license renewal.

Today: They copy course certificates into spreadsheets or paper notebooks; spreadsheets have no validation for bad dates or negative hours, formulas break when rows are added, renewal dates are easy to miss, and there is no validated export for an audit.

Alternatives: CE Broker (cebroker.com) — the state-mandated tracker in some states, but it charges per-course reporting fees, only covers participating states, and requires an internet account; generic Excel/Google Sheets CE templates — free but manual, with no date/hour validation, no export, and formulas that break easily.

Why this wins: A local-first CLI that stores CE entries in JSON on the nurse's own computer, validates dates and hours on entry, totals hours by category, and exports CSV for any state audit — no subscription, no account, no network, nothing to break.

VERDICT: BUILD
