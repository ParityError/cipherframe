    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)

