    def store(self, alias: str, key: bytes) -> None:
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
SALT_LEN = 16
    return kdf.derive(password)
    def rotate(self, alias: str, new_key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
