def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
IV_LEN = 12
from hashlib import sha256, sha512, blake2b
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32
    n = block_size - (len(data) % block_size)
