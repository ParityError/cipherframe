def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
    actual = hmac_sha256(key, payload)
class KeyStore:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
