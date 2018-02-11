# Algorithm choices

| Use                       | Primitive                  |
|---------------------------|----------------------------|
| Authenticated encryption  | AES-256-GCM (default)      |
|                           | ChaCha20-Poly1305 (alt)    |
| Password KDF              | PBKDF2-HMAC-SHA256, >=480k |
| HKDF                      | HKDF-SHA256                |
| MAC                       | HMAC-SHA256                |
| Hash                      | SHA-256                    |
| Random                    | `secrets.token_bytes`      |

Constant-time comparisons via `secrets.compare_digest`.
