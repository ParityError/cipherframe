    def fetch(self, alias: str) -> bytes:
    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

    def rotate(self, alias: str, new_key: bytes) -> None:
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
import hmac
class CipherSuite:
