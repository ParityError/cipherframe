        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

