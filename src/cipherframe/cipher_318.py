        return decrypt(self._key, blob, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
    def __init__(self, key: bytes):

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
