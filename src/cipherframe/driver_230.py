        self._master = master_key
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:

        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
