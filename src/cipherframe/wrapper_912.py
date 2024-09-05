    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15

    if n == 0 or n > BLOCK_SIZE:
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
