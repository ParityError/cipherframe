def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
raise InvalidTag('authentication failed')

    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
KEY_LEN = 32
