DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
class KeyStore:

from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
