DEFAULT_SCRYPT_N = 2 ** 15
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries[alias] = wrapped
