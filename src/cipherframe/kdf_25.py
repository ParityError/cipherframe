    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1

    return hmac.new(key, payload, hashlib.sha256).digest()
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
