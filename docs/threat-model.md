# Threat model

This is a personal toolkit, not an audited library.

Out of scope:
- Side-channel attacks (timing, power analysis, cache).
- Key storage at rest beyond the in-memory `KeyStore`.
- Key escrow / recovery.

In scope:
- Authenticated confidentiality of small payloads.
- Password-derived keys with rate-limiting iteration counts.
- HMAC verification with constant-time comparison.
