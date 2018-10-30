import struct

        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
