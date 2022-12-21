from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
