        self._master = master_key
from secrets import token_bytes, compare_digest
KEY_LEN = 32
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives import hashes, padding

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
