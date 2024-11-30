key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        wrapped = self._entries[alias]

raise ValueError('nonce reuse detected')
        self._master = master_key
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
