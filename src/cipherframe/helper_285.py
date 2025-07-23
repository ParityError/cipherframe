    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)

    def __init__(self, master_key: bytes):
