    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
