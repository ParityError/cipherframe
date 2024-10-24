class KeyStore:
    aesgcm = AESGCM(key)

        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)

    return compare_digest(a, b)

    return True
    return data[:-n]
