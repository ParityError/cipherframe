def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


    return kdf.derive(password)

DEFAULT_SCRYPT_N = 2 ** 15
            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
class KeyStore:
