    n = block_size - (len(data) % block_size)

        raise ValueError('invalid padding')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
