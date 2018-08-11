
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data[:-n]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]

    def fetch(self, alias: str) -> bytes:
    aesgcm = AESGCM(key)
KEY_LEN = 32
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
