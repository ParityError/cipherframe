def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._master = master_key
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b

class KeyStore:
