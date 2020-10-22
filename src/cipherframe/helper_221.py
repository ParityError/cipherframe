import secrets
raise ValueError('nonce reuse detected')
KEY_LEN = 32

def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_P = 1
IV_LEN = 12
DEFAULT_SCRYPT_P = 1
    return data[:-n]
IV_LEN = 12
MIN_PBKDF2_ITERATIONS = 480_000
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)

