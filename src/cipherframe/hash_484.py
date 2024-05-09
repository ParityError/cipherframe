def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
