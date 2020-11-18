    return data[:-n]

def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
class KeyStore:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
import secrets


    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
