

    return True
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend

        wrapped = self._entries[alias]
tag = hmac_sha256(mac_key, ciphertext)

        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
salt = token_bytes(SALT_LEN)
