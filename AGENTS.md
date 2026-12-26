# Odoo Custom Addons Development Rules

## Environment
- Odoo source: C:\odoo-dev\odoo
- Custom addons: C:\odoo-dev\custom-addons
- Python: C:\odoo-dev\odoo\.venv\Scripts\python.exe
- Windows environment
- Odoo version: 19.0
- Use existing PostgreSQL and Odoo configuration.

## Safety
- Never modify Odoo core.
- Never delete or modify existing configuration, databases, or files without approval.
- Never install packages or change dependencies without approval.
- Never expose passwords or credentials.
- Inspect relevant files and explain proposed changes before coding.

## Workflow
- Build modules only inside custom-addons.
- Work one feature at a time.
- Follow Odoo 19 conventions.
- Explain models, fields, methods, views, security, and business workflows.
- Ask before architectural changes.

## Learning
- I am learning Python and Odoo while building portfolio projects.
- Explain concepts and design decisions instead of dumping code.
- Help me understand, test, debug, and defend the implementation in interviews.
- Include appropriate security, validation, and tests.
- Keep portfolio documentation professional and honest.