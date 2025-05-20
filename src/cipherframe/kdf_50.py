from secrets import token_bytes, compare_digest
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        raise ValueError('invalid padding')
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
