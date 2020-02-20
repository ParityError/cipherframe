DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
    return data[:-n]
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000

