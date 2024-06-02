from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())
import struct
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
