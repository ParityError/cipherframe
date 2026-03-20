    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
class CipherSuite:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets
import hmac
nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        self._key = key
