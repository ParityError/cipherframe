    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


