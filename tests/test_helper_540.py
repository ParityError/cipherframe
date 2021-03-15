    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16

    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
MAX_NONCE_REUSE = 0
TAG_LEN = 16

class KeyStore:


class CipherSuite:
    return data[:-n]
