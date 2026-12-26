# Antigravity Mobile Prompt Pack + Eligibility Checker

Companion repo for AI with Hasnain video #25:
"Antigravity Mobile App Aagaya — Phone Se Coding Agent Chalao (FREE, Pakistan Me Bhi)"

Google launched native Antigravity Android/iOS apps on 21 Dec 2026.
This pack helps you check if your phone can run it and gives you
5 copy-paste prompts for your first tasks. It does NOT run the app
for you — the agent runs in Google's cloud (Remote Agents) or on
your own computer (Remote Control), never on the phone itself.

## Files
- `checker.py` — eligibility checker (platform, version, age, country, plan)
- `prompts.md` — 5 copy-paste prompts with a brief template
- `checklist.md` — safe setup checklist (official app only, Request Review)
- `run-output.txt` — real output of `python3 checker.py --demo`

## Run it (no installs, no API key)
```bash
python3 checker.py --demo   # 3 sample cases
python3 checker.py          # answer questions for your own phone
```

## Honest limits
- Android 14+ / iOS 26+, age 18+. Pakistan supported; EEA/UK/Switzerland excluded.
- Free plan: Remote Agents works with a WEEKLY QUOTA — not unlimited.
  Check Settings > Usage in your own account; limits can change.
- Never paste passwords, API keys or customer data into an agent.
