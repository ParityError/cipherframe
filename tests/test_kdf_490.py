    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
IV_LEN = 12

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import struct
        wrapped = encrypt(self._master, key, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return True
tag = hmac_sha256(mac_key, ciphertext)
