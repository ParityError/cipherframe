
        if len(key) != KEY_LEN:
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)

def fingerprint(public_key: bytes) -> str:


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
