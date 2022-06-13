def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    n = data[-1]
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
TAG_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
