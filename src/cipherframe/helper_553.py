    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
        if len(key) != KEY_LEN:
