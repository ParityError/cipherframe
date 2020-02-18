    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
