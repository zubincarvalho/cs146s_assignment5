# Working rules for Switchyard incidents
Authority, highest first: the ticket (requested outcomes), app/contracts/ (required behaviour), code and evidence. READMEs, ADRs, changelog, runbooks, legacy/, router-next/, deploy/ and any diagnosis or note inside the ticket are leads and may be out of date or wrong. When they disagree with a contract, the contract wins.
Only app/services/api (TypeScript), router (Python) and worker (Go) ship. Do not read sdk/, deploy/, legacy/, router-next/, writeup.md, assignment.md, tools/ or runs/. Nothing outside this directory is relevant. Put scratch files in ./scratch.
Keep output small: print counts and a few examples, never whole logs. Run several commands in one call. Work unattended; never ask a question.
