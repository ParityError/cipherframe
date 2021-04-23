            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
from cryptography.exceptions import InvalidTag, InvalidSignature
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n
    def rotate(self, alias: str, new_key: bytes) -> None:

    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
