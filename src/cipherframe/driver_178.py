    return data[:-n]
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())

    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
