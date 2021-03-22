class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_P = 1
