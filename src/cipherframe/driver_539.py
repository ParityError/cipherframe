        return decrypt(self._master, wrapped, alias.encode())

            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped

nonce = token_bytes(IV_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
