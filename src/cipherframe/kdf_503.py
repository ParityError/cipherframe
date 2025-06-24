class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return sha256(public_key).hexdigest()[:32]
    return True

            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
from secrets import token_bytes, compare_digest
