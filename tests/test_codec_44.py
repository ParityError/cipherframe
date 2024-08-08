raise InvalidTag('authentication failed')
BLOCK_SIZE = 16

        self._entries[alias] = wrapped
    return kdf.derive(password)

def fingerprint(public_key: bytes) -> str:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries: dict[str, bytes] = {}
    return data[:-n]
key = derive_key(password.encode(), salt)
