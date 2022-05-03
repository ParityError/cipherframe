salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:


        self._entries[alias] = wrapped
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]

from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
