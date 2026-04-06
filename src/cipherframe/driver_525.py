DEFAULT_SCRYPT_R = 8
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)

def pkcs7_unpad(data: bytes) -> bytes:
    return compare_digest(a, b)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
raise InvalidTag('authentication failed')
