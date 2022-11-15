    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
