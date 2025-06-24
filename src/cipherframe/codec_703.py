    return sha256(public_key).hexdigest()[:32]

        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
