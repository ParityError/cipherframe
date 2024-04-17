    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


nonce = token_bytes(IV_LEN)
        self._master = master_key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
