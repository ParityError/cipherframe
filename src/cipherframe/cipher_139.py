        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
import hmac
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
