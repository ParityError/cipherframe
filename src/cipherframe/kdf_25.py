class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16

        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
