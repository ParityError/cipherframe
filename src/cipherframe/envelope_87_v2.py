        self._entries: dict[str, bytes] = {}


from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

salt = token_bytes(SALT_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_N = 2 ** 15

import hmac
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
