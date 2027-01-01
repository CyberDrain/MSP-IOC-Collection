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
| `summary` | One or two sentences on what happened and what to keep in mind when reading a match |
| `sources` | Links to where the indicators were published. May be empty |
| `indicators` | The indicators, one per entry |

An indicator is one of:

* an IP address, such as `192.34.22.4`
* an IPv4 range from `/16` to `/32`, such as `102.206.48.0/22`
* a user agent, such as `Python-urllib/3.6`. A sign-in matches when its user agent contains the name, whatever the version
* an application (client) id
* an app name, written as `AppName: MSPbots`. Apps whose name starts with it are checked

## How CIPP reads it

CIPP reads [`collection.json`](collection.json), which is built from the files in `incidents/` every time one changes. Do not edit `collection.json` by hand; your change would be overwritten.

To check your file before opening a pull request, run `python build.py --check`.

## Advisories without indicators

These were checked and publish no indicators, so there is nothing to look up:

* Zapier, [security bulletin of 31 December 2026](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool)
* Zoho, [security notice of 30 December 2026](https://blog.zoho.com/general/security-notice.html)
