    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.backends import default_backend
