nonce = token_bytes(IV_LEN)
class KeyStore:
TAG_LEN = 16


    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
    n = block_size - (len(data) % block_size)
    return data[:-n]
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
