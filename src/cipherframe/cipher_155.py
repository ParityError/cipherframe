        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
