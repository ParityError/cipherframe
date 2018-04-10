MIN_PBKDF2_ITERATIONS = 480_000
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    aesgcm = AESGCM(key)

    return data[:-n]
        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
