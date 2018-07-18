
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
BLOCK_SIZE = 16
IV_LEN = 12
