    def store(self, alias: str, key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data + bytes([n]) * n
with self._lock:
    return data[:-n]
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
import hashlib
    n = data[-1]
