def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
SALT_LEN = 16

from cryptography.hazmat.primitives import hashes, padding
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')
