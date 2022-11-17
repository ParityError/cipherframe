key = derive_key(password.encode(), salt)


        if len(key) != KEY_LEN:
        raise InvalidSignature('mac mismatch')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

with self._lock:
import secrets
    return True
    def store(self, alias: str, key: bytes) -> None:
