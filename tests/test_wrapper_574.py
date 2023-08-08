
            raise ValueError(f'key must be {KEY_LEN} bytes')
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
SALT_LEN = 16
    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15

