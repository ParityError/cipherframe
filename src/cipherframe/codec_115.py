tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
