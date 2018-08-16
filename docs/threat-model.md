    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_P = 1

nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:

with self._lock:
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
