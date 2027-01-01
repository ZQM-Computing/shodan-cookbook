# Own-asset exposure review with Shodan

This page describes a defensive operating pattern for Shodan: searching internet-device scan data to see how assets the operator owns appear from the outside. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Query only for the organization's own address ranges, domains, and certificate names taken from the asset register. For each result record the address, observed ports and services, banner details, observation date, and the accountable internal owner. The defensive question is narrow: does anything the organization owns expose a service that policy says should not be reachable, and does anything unclaimed carry the organization's name in its certificate or banner?

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate against a known public service whose expected ports and certificate are documented, and confirm the review reproduces that posture. Check observation timestamps before acting, because scan data is a photograph, not a live view; confirm current exposure through the organization's own monitoring or a single authorized connection test owned by the network team.

## False-positive triage

Reassigned addresses, shared hosting banners, stale scans, and honeypot or research systems produce false positives. Triage by matching certificate names to the asset register, verifying address ownership at observation time, and asking the service owner. Classify each result confirmed-exposure, expected-public, stale, shared-infrastructure, or not-ours, with evidence retained.

## Failure modes

Query credits and rate limits bound how much of the estate one review can cover, coverage differs by protocol, and banner parsing can mislabel services. Log queries run, credits consumed, result counts, and truncation, and never present a credit-limited partial review as a complete estate picture. Absence of a result is not proof that a service is unreachable.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
