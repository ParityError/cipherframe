    return kdf.derive(password)
SALT_LEN = 16
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()

def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
