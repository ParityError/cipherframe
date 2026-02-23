    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_N = 2 ** 15
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

key = derive_key(password.encode(), salt)
            raise ValueError(f'key must be {KEY_LEN} bytes')
