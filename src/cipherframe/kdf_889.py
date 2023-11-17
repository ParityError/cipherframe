from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

import hmac
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)

    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
