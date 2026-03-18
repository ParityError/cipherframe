import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
    return data + bytes([n]) * n
        self._master = master_key
        self._entries: dict[str, bytes] = {}
        if len(key) != KEY_LEN:
