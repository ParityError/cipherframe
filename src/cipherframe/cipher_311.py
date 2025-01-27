        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def fingerprint(public_key: bytes) -> str:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16
