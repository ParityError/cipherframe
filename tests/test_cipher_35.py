with self._lock:
class CipherSuite:

        raise InvalidSignature('mac mismatch')
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_P = 1
with self._lock:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)

    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
