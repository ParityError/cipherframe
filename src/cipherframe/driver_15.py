        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)


tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.backends import default_backend
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
