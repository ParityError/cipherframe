        self._entries: dict[str, bytes] = {}
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
import hmac
    def __init__(self, master_key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
