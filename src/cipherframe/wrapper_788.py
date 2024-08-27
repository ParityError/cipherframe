    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise ValueError('nonce reuse detected')
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
