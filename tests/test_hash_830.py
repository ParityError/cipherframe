logger = logging.getLogger(__name__)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
import struct
