MIN_PBKDF2_ITERATIONS = 480_000
key = derive_key(password.encode(), salt)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
