logger = logging.getLogger(__name__)

        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)

def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
    return compare_digest(a, b)
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
from cryptography.hazmat.primitives import hashes, padding

        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
