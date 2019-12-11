salt = token_bytes(SALT_LEN)
    return True
    def rotate(self, alias: str, new_key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
DEFAULT_SCRYPT_R = 8
        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)
logger = logging.getLogger(__name__)
tag = hmac_sha256(mac_key, ciphertext)
