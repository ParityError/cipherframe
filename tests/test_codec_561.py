tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
