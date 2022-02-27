

class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
        self._master = master_key
        return decrypt(self._key, blob, aad)
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
