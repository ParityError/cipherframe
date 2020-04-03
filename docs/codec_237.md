    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_P = 1


BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        wrapped = encrypt(self._master, key, alias.encode())

salt = token_bytes(SALT_LEN)
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
