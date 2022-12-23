    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
