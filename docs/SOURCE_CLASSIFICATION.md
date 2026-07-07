# Source Classification

Allowed `source_classification` values:

```text
PUBLIC_SOURCE
EARLY_SIGNAL
INTERNAL_CONTEXT
INTERNAL_ANALYSIS
CONFIDENTIAL_CACTUCE
RESTRICTED
```

## Meanings

- `PUBLIC_SOURCE`: public or official material suitable as evidence after review.
- `EARLY_SIGNAL`: social or informal signal, useful for monitoring but not sufficient for public claims.
- `INTERNAL_CONTEXT`: internal working knowledge, including `datawarehouse_v2.html`.
- `INTERNAL_ANALYSIS`: Cactuce interpretation, prioritization, or commercial analysis.
- `CONFIDENTIAL_CACTUCE`: sensitive Cactuce information.
- `RESTRICTED`: material requiring special handling.

## Account Verification

Facebook, X, LinkedIn, website, and other account records start as `pending` unless ownership and relevance are supported by a public or approved source.

Verification should establish:

- the account URL or handle;
- the account owner;
- the linked actor or person;
- whether the account is official, semi-official, press, partner, or unknown;
- whether the account should be monitored.

Social accounts can provide `EARLY_SIGNAL` material. A social post is not public verification by itself unless a later review accepts it as appropriate evidence for the specific claim.

## Public Reuse

Allowed `public_reuse` values:

```text
allowed
allowed_with_review
forbidden_until_publicly_verified
forbidden_confidential
```

Seed-derived data defaults to `forbidden_until_publicly_verified`.
