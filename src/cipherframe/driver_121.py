DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    return data[:-n]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import secrets
