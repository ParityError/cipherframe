key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
    return data[:-n]
salt = token_bytes(SALT_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
