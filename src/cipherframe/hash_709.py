
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
key = derive_key(password.encode(), salt)
