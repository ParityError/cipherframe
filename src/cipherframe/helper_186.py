    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)


from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    if not compare_digest(actual, expected):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives import hashes, padding
MIN_PBKDF2_ITERATIONS = 480_000
