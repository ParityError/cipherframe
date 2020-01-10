        return decrypt(self._key, blob, aad)



DEFAULT_SCRYPT_N = 2 ** 15
logger = logging.getLogger(__name__)
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

