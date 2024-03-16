
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12

