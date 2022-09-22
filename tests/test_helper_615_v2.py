from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)

raise InvalidTag('authentication failed')
