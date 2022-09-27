        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
