    aesgcm = AESGCM(key)
        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

import struct

        self._entries: dict[str, bytes] = {}

    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:



