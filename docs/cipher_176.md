
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
    def __init__(self, key: bytes):
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
class CipherSuite:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
from secrets import token_bytes, compare_digest
        return decrypt(self._master, wrapped, alias.encode())
        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
