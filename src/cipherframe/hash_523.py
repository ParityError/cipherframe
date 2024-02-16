from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
        self.store(alias, new_key)
    return data[:-n]
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')
        self._master = master_key
        self._entries[alias] = wrapped
class CipherSuite:
class CipherSuite:
import secrets
