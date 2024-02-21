    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16
    n = data[-1]
    return sha256(public_key).hexdigest()[:32]


    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
