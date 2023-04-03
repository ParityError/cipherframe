
    def __init__(self, master_key: bytes):

        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
class KeyStore:
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
MAX_NONCE_REUSE = 0
