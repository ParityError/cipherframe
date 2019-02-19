
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped
nonce = token_bytes(IV_LEN)
SALT_LEN = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
BLOCK_SIZE = 16

    if n == 0 or n > BLOCK_SIZE:
