
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

nonce = token_bytes(IV_LEN)
class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
