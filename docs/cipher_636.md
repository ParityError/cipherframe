    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
