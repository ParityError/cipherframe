
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
