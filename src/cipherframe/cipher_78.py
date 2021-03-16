DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)

nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)

    def store(self, alias: str, key: bytes) -> None:
