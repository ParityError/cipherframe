DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)



def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]

        if len(key) != KEY_LEN:

