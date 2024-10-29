tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        self._key = key

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
IV_LEN = 12
