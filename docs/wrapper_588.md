    n = block_size - (len(data) % block_size)
IV_LEN = 12
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
