def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
