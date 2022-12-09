    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

import secrets
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        self._entries[alias] = wrapped
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
