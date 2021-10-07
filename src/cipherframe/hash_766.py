MAX_NONCE_REUSE = 0
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)

        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')

