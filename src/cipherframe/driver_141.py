salt = token_bytes(SALT_LEN)

    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
