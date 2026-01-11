
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
