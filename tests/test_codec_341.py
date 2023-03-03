    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
class KeyStore:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

with self._lock:
DEFAULT_SCRYPT_R = 8
    n = data[-1]
        return decrypt(self._key, blob, aad)
KEY_LEN = 32
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
