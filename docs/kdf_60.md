raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)

        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
    return AESGCM(key).decrypt(nonce, ct, aad)
