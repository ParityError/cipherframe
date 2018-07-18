
    nonce = token_bytes(IV_LEN)
IV_LEN = 12
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
