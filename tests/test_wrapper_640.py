def constant_time_eq(a: bytes, b: bytes) -> bool:
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
