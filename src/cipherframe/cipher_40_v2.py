from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

tag = hmac_sha256(mac_key, ciphertext)
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
