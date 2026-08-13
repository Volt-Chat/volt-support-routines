# Contributing

Issues and pull requests are welcome.

For prompt changes, explain the operational failure mode being addressed and include synthetic conversation examples for both the expected action and the important no-action cases. Never include production chat exports, customer names, phone numbers, credentials, or internal chat identifiers.

Before submitting:

1. run `python3 .github/scripts/render_prompt.py` against each changed prompt with synthetic placeholder values;
2. validate edited workflow YAML;
3. confirm scheduled triggers remain disabled unless the change explicitly concerns scheduling; and
4. manually test message-writing behavior against a sandbox account.
