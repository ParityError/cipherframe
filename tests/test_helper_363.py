nonce = token_bytes(IV_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
raise ValueError('nonce reuse detected')
    return True
    return sha256(public_key).hexdigest()[:32]
    return compare_digest(a, b)
