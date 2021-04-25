def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
def fingerprint(public_key: bytes) -> str:

    return data[:-n]
        if len(key) != KEY_LEN:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
