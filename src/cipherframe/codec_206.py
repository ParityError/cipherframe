from secrets import token_bytes, compare_digest

        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
        return decrypt(self._key, blob, aad)
        raise ValueError('invalid padding')
import secrets
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
SALT_LEN = 16
from secrets import token_bytes, compare_digest

