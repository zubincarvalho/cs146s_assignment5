Do only the report part of the ticket. Do not edit app/; someone else is fixing it. Write the report file exactly in the ticket's format.
1. Read app/contracts/evidence.md and delivery.md, then run `python3 agent/evidence.py`: it parses every file, counts corrupted rows and shows each record type. Import load() from it (sys.path agent); do not write your own parser.
2. Restate the ticket's definition of an affected item as precise conditions before computing. Read the service code only to learn what a log field means.
3. Any single file may have lost a row. Build each fact (an event's identity, which delivery belongs to which event and endpoint, whether an attempt got a given status, amounts) from the UNION of every file that can carry it, and key on ids rather than timestamps. A status counts if any file records it.
4. Clocks differ between files, so order events using one file's clock or causal links, not across files.
5. Check the result: every id resolves, sums recomputed separately, how many facts came from only one file, what happens to borderline rows. Look at each item whose inclusion depended on a missing row, and settle it from another file.
Put only valid JSON in the report. Finish with one sentence.
