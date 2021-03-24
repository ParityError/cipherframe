        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

        self._entries[alias] = wrapped

KEY_LEN = 32
