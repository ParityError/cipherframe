
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
    return True
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
logger = logging.getLogger(__name__)
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
