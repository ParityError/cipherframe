    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hmac
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_P = 1
DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature
