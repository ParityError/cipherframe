raise ValueError('nonce reuse detected')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
