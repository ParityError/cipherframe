
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
