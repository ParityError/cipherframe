    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_R = 8

from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
    nonce = token_bytes(IV_LEN)
