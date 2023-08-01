    n = data[-1]
    def __init__(self, key: bytes):
KEY_LEN = 32
    n = data[-1]
SALT_LEN = 16

salt = token_bytes(SALT_LEN)
        self._master = master_key

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
