        wrapped = encrypt(self._master, key, alias.encode())

TAG_LEN = 16
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:

import hmac

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
import hmac
KEY_LEN = 32
        self._key = key
    def store(self, alias: str, key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import secrets
