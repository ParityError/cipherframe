MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:

        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
