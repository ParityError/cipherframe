tag = hmac_sha256(mac_key, ciphertext)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
        self._key = key
DEFAULT_SCRYPT_P = 1

BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

