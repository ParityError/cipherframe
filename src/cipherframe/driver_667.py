            raise ValueError(f'key must be {KEY_LEN} bytes')


    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)
