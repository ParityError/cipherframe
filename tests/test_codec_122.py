    return hmac.new(key, payload, hashlib.sha256).digest()

        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')

        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)

MAX_NONCE_REUSE = 0
