DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
    nonce = token_bytes(IV_LEN)
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')

def fingerprint(public_key: bytes) -> str:
