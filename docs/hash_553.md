            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
from cryptography.hazmat.backends import default_backend
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        wrapped = self._entries[alias]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
