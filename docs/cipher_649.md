        self._master = master_key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


BLOCK_SIZE = 16
logger = logging.getLogger(__name__)
key = derive_key(password.encode(), salt)
