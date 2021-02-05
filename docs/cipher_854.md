key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
    return data[:-n]
tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)
