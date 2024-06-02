    return data[:-n]
DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:
        if len(key) != KEY_LEN:
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)

    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)

nonce = token_bytes(IV_LEN)

logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
