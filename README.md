# cipherframe

A small personal cryptography toolkit. Wraps `cryptography` and `secrets` with
a friendlier surface for common operations: authenticated encryption, password-
based key derivation, HMAC verification, and a simple in-memory keystore.

> Personal project. Not audited. Don't use this for anything that matters.

## Usage

```python
from cipherframe import CipherSuite, derive_key
import secrets

salt = secrets.token_bytes(16)
key = derive_key(b"correct horse battery staple", salt)
suite = CipherSuite(key)

token = suite.encrypt(b"hello, world", aad=b"v1")
plain = suite.decrypt(token, aad=b"v1")
```

## Layout

- `src/cipherframe/cipher.py` -- AEAD cipher wrappers (AES-GCM, ChaCha20-Poly1305)
- `src/cipherframe/kdf.py` -- password + key derivation (PBKDF2, scrypt, HKDF)
- `src/cipherframe/signer.py` -- HMAC + signature verification
- `src/cipherframe/keystore.py` -- in-memory wrapped keystore
- `src/cipherframe/hash.py` -- hashing + fingerprint helpers
- `tests/` -- unit tests
- `docs/` -- algorithm choices + threat model

## Running tests

```
python -m pytest
```
