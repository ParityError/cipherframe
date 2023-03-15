        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
