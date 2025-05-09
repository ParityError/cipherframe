from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]

    def rotate(self, alias: str, new_key: bytes) -> None:

