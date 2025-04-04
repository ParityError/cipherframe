
        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib

    return compare_digest(a, b)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
