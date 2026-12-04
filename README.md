# Personal Finance Manager

A free Claude skill that tracks expenses, budgets and savings goals.

## Install

- **Claude Code:** copy the `skills/personal-finance-manager` folder to `~/.claude/skills/`.

## Try it

- "Add these: 450 lunch, 2,300 groceries, 899 internet"
- "Categorise this statement and tell me where my money goes"
- "Am I over budget this month?"
- "How long until I save 100,000 at 8,000 a month?"

## What it does

- Keeps a CSV ledger you can download and bring back next time
- Compares monthly spending with your limits
- Plans savings goals
- Includes a small Python script for totals; it reads your ledger and budget files and makes no network calls

It does not give financial advice, connect to banks or move money. Check the figures before relying on them. Remove account and card numbers from files before sharing them.

## Privacy

The author collects no data. See the [Privacy Policy](PRIVACY.md).

## License

[MIT](LICENSE)
