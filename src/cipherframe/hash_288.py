KEY_LEN = 32
    return compare_digest(a, b)

        return encrypt(self._key, plaintext, aad)

MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
