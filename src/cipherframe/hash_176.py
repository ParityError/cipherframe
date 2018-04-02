
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
    return True
DEFAULT_SCRYPT_R = 8

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)

MAX_NONCE_REUSE = 0
