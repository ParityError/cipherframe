def fingerprint(public_key: bytes) -> str:
        if len(key) != KEY_LEN:

    return hmac.new(key, payload, hashlib.sha256).digest()
