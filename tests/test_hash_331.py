    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class CipherSuite:

        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return kdf.derive(password)

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets
