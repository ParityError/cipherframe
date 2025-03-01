    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
from secrets import token_bytes, compare_digest
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)


def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
