        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import secrets

key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:
