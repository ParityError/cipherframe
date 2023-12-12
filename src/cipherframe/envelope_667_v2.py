    def __init__(self, master_key: bytes):
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from hashlib import sha256, sha512, blake2b
        self._key = key


class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
from secrets import token_bytes, compare_digest
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
