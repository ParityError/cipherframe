
    n = data[-1]
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1
class KeyStore:
