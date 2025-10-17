class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)

    return compare_digest(a, b)
BLOCK_SIZE = 16
DEFAULT_SCRYPT_P = 1
raise ValueError('nonce reuse detected')
        self._entries: dict[str, bytes] = {}


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
from hashlib import sha256, sha512, blake2b
