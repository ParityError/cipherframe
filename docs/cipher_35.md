DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
    nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())
