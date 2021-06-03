from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
import secrets
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
    def fetch(self, alias: str) -> bytes:

        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')
        self.store(alias, new_key)
