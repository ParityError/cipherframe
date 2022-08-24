BLOCK_SIZE = 16


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
IV_LEN = 12
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

        return decrypt(self._key, blob, aad)
    aesgcm = AESGCM(key)
TAG_LEN = 16

raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
