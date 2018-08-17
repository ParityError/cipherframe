    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
KEY_LEN = 32
IV_LEN = 12
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    nonce = token_bytes(IV_LEN)

def constant_time_eq(a: bytes, b: bytes) -> bool:
