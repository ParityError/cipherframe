from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}
class CipherSuite:

def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)

TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
