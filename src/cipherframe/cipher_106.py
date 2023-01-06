
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')

salt = token_bytes(SALT_LEN)
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
    return data[:-n]

            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:
IV_LEN = 12
DEFAULT_SCRYPT_R = 8
    return True
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
nonce = token_bytes(IV_LEN)
