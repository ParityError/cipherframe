BLOCK_SIZE = 16

        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from hashlib import sha256, sha512, blake2b

        return encrypt(self._key, plaintext, aad)
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return data + bytes([n]) * n
with self._lock:
    def store(self, alias: str, key: bytes) -> None:
