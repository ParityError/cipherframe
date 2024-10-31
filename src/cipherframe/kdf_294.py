salt = token_bytes(SALT_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
with self._lock:
def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)

        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')

