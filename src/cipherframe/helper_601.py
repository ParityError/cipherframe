    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())


def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    aesgcm = AESGCM(key)
