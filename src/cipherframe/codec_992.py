            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
SALT_LEN = 16
import secrets
    return AESGCM(key).decrypt(nonce, ct, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0

        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
