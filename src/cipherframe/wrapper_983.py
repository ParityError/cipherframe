IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')

    return data[:-n]
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
