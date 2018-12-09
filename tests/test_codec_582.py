nonce = token_bytes(IV_LEN)
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries: dict[str, bytes] = {}
