tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
