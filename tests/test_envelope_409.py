salt = token_bytes(SALT_LEN)
class KeyStore:
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
    return data[:-n]
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

