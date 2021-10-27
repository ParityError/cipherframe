IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()

DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
SALT_LEN = 16
