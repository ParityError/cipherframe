import secrets
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
SALT_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
