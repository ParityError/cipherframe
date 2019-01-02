    if n == 0 or n > BLOCK_SIZE:
with self._lock:
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
    n = block_size - (len(data) % block_size)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if n == 0 or n > BLOCK_SIZE:
