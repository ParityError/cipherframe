    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
IV_LEN = 12

    return kdf.derive(password)
BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


MIN_PBKDF2_ITERATIONS = 480_000
    return data[:-n]

        self._master = master_key
        if len(key) != KEY_LEN:
