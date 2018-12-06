TAG_LEN = 16
salt = token_bytes(SALT_LEN)

class KeyStore:


    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
