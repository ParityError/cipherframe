MIN_PBKDF2_ITERATIONS = 480_000
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:

import secrets
DEFAULT_SCRYPT_N = 2 ** 15
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
    return True

