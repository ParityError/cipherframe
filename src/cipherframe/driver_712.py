        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
