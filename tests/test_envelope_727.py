def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce = token_bytes(IV_LEN)
        self._master = master_key
    aesgcm = AESGCM(key)
    return kdf.derive(password)
        if len(key) != KEY_LEN:
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
