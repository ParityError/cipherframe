key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
