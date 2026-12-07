# ADR-030: Post-Quantum Cryptography (ML-KEM / ML-DSA)

**Version 1.0.0** · MythosMUD · 2026-12-07

---

## AI READING INSTRUCTION

Read `[SPEC]` and `[BUG]` blocks for authoritative facts.
Read `[NOTE]` only if additional context is needed.
`[?]` blocks are unverified — treat with lower confidence.

---

## 1. Overview

**[SPEC]**
**Status:** Accepted (policy); no runtime code changes are required by this ADR
**Date:** 2026-12-07
**Prerequisite tracked in:** [#1248](https://github.com/arkanwolfshade/MythosMUD/issues/1248)

Prefer ML-KEM (FIPS 203) and ML-DSA (FIPS 204) over elliptic-curve, finite-field Diffie-Hellman and RSA wherever it
is possible and appropriate. Existing components move when they are next touched for another reason.

## 2. Context

**[NOTE]**
A large quantum computer would break ECDHE, DHE, RSA and ECDSA/EdDSA. The two uses are not equally urgent. Traffic
recorded today can be decrypted later, so key exchange matters now. A signature is checked at connection time, so a
future forgery cannot reach back into past sessions.

**[SPEC]** Inventory on 2026-12-07:

| Component                             | Cryptography today                                            | Post-quantum position                     |
| ------------------------------------- | ------------------------------------------------------------- | ----------------------------------------- |
| Access, reset and verification tokens | HS256 (HMAC), PyJWT and fastapi-users                         | Symmetric; acceptable                     |
| Password hashing                      | Argon2id                                                      | Symmetric; acceptable                     |
| Random values                         | `secrets`, `crypto.getRandomValues`                           | Acceptable                                |
| NATS (local mTLS)                     | RSA-2048 private-CA certificates; TLS off by default          | Signature rule applies at next issue (§3) |
| PostgreSQL                            | asyncpg default `ssl='prefer'`: opportunistic, never verified | Blocked on verified TLS (#1248)           |
| Production HTTPS/WSS edge             | Not deployed                                                  | Acceptance criterion (§3)                 |

## 3. Decision

**[SPEC]**

1. **Key exchange.** Every TLS endpoint we configure prefers the hybrid group `X25519MLKEM768` and allows classical
   `X25519` as a fallback.
2. **Production edge.** Whatever terminates production HTTPS/WSS must offer `X25519MLKEM768` (OpenSSL 3.5 or later,
   or an equivalent). The nginx template in `.cursor/rules/nginx.mdc` is TLS 1.3 only.
3. **Verified TLS first.** Production service links (PostgreSQL, NATS) must use TLS with certificate verification.
   Rule 1 then applies to them. Tracked in #1248.
4. **Signatures.** When private-CA certificates are issued or reissued (today: NATS), use ML-DSA-65 if every peer
   verifies it. Otherwise keep the classical algorithm and record the blocker in this ADR.
5. **Symmetric cryptography stays.** HS256, Argon2id and CSPRNG use are acceptable. HMAC secrets are at least 256
   bits.
6. **No new classical-only cryptography.** New signing or key exchange must be ML-KEM, ML-DSA, or a hybrid that
   includes one of them. Do not add a new ECC-only or RSA-only scheme.
7. **Tokens.** Move to ML-DSA once our token libraries support it. The standard exists
   ([RFC 9964](https://datatracker.ietf.org/doc/rfc9964/)); PyJWT 2.15.1 has no ML-DSA support.

**[SPEC]** Out of scope: git, SSH and GPG signing, signing done by GitHub, and the TLS of third-party services we
only call.

## 4. Alternatives Considered

**[NOTE]**

- **Pure ML-KEM, no classical component:** loses the protection a hybrid gives against a flaw in ML-KEM or its
  implementation, and has little ecosystem support.
- **Require the hybrid group, no fallback:** clients and tools without post-quantum support could not connect.
- **Composite (ML-DSA plus classical) signatures:** still an Internet-Draft for JOSE, with thin tooling.
- **ML-DSA tokens now:** needs a new library and key management for little gain over HS256 in a single server that
  both signs and verifies.

## 5. Consequences

**[SPEC]**

- Positive: new TLS and signing work starts post-quantum; symmetric code needs no change.
- Negative: nothing deployed gets post-quantum protection from this ADR alone.
- Neutral: an `ssl_ecdh_curve` list also limits ECDSA certificate curves in nginx, so an ECDSA certificate needs its
  curve appended to the list.

## 6. Revisit Triggers

**[SPEC]**

- A production edge is chosen (rule 2).
- NATS certificates are regenerated; `scripts/generate_nats_local_certs.ps1` issues them for 825 days (rule 4).
- PyJWT and fastapi-users gain ML-DSA support (rule 7).

**[?]** Whether nats-server 2.10.25 (a Go binary) accepts ML-DSA certificates or negotiates `X25519MLKEM768` has not
been tested. Check both before applying rule 4 to NATS.
