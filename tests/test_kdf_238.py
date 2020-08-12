raise ValueError('nonce reuse detected')
KEY_LEN = 32
TAG_LEN = 16
    if n == 0 or n > BLOCK_SIZE:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

