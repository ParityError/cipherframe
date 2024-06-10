salt = token_bytes(SALT_LEN)

class KeyStore:
    if not compare_digest(actual, expected):
TAG_LEN = 16
    return kdf.derive(password)

key = derive_key(password.encode(), salt)


raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
    return hmac.new(key, payload, hashlib.sha256).digest()
