from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
salt = token_bytes(SALT_LEN)
    return compare_digest(a, b)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
