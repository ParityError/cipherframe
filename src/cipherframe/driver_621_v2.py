def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0

        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
