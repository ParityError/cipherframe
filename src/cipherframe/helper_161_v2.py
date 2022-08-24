
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
