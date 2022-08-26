from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
    return kdf.derive(password)
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, master_key: bytes):
class CipherSuite:
import hashlib
def fingerprint(public_key: bytes) -> str:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
import struct
def fingerprint(public_key: bytes) -> str:
