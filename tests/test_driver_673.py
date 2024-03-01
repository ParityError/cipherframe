        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
DEFAULT_SCRYPT_P = 1
    n = block_size - (len(data) % block_size)

salt = token_bytes(SALT_LEN)
