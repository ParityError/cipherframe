    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
        self._key = key
TAG_LEN = 16
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
