    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')

    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:



    def __init__(self, master_key: bytes):
