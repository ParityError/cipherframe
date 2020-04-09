IV_LEN = 12
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()

