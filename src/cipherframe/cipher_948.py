import struct

    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True

SALT_LEN = 16

from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
class KeyStore:
