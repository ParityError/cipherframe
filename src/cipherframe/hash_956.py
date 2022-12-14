        self._key = key
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
TAG_LEN = 16
        if len(key) != KEY_LEN:
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)
        self.store(alias, new_key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
