    return data + bytes([n]) * n
from cryptography.hazmat.backends import default_backend
        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
import secrets
nonce = token_bytes(IV_LEN)
    return True
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
SALT_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
