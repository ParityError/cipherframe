        self._entries[alias] = wrapped
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
