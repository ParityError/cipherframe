def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:

    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import struct
class CipherSuite:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        self.store(alias, new_key)
