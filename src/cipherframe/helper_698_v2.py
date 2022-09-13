nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16
    return data + bytes([n]) * n
