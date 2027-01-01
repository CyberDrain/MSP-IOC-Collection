# MSP-IOC-Collection

A collection of indicators of compromise (IOCs) from security incidents at vendors that MSPs use. CIPP's IOC Lookup reads this collection, so you can pick an incident and check your tenants for it.

## Adding or updating an incident

Each incident is one file in [`incidents/`](incidents). To add one:

1. Copy [`TEMPLATE.json`](TEMPLATE.json) to `incidents/<vendor>-<year>-<month>.json`, for example `incidents/thread-2026-12.json`. Use lowercase letters, numbers and dashes.
2. Fill in the fields below.
3. Open a pull request. The file is checked automatically.

To add indicators to an existing incident, edit its file and open a pull request.

Only add indicators that the vendor or a named researcher has published, and link the source. If an indicator also matches normal traffic, say so in the summary.

| Field | What it holds |
| --- | --- |
| `name` | The name shown in CIPP, such as `Thread (December 2026)` |
| `vendor` | The vendor or party the incident is about |
| `date` | When the incident started, as `YYYY-MM-DD` or `YYYY-MM` |
| `start`, `end` | Optional. When the reported malicious activity started and ended, in UTC, as `YYYY-MM-DD` or `YYYY-MM-DDTHH:MMZ`. CIPP searches from at least a day before the start up to now, so activity outside the reported window is still found |
| `summary` | One or two sentences on what happened and what to keep in mind when reading a match |
| `sources` | Links to where the indicators were published. May be empty |
| `indicators` | The indicators, one per entry |

An indicator is one of:

* an IP address, such as `192.34.22.4`
* an IPv4 range from `/16` to `/32`, such as `102.206.48.0/22`
* a user agent, such as `Python-urllib/3.6`. A sign-in matches when its user agent contains the text as written, so a version matches only that version. Write the name alone, such as `Python-urllib`, to match every version
* an application (client) id
* an app name, written as `AppName: MSPbots`. Apps whose name starts with it are checked
* the start of a user name, written as `UserName: zz`. Accounts whose sign-in name or display name starts with it are checked, including deleted accounts, with their sign-ins and the changes made to and by them

## How CIPP reads it

CIPP reads [`collection.json`](collection.json), which is built from the files in `incidents/` every time one changes. Do not edit `collection.json` by hand; your change would be overwritten.

To check your file before opening a pull request, run `python build.py --check`.
