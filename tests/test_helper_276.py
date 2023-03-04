def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return data + bytes([n]) * n

            raise ValueError(f'key must be {KEY_LEN} bytes')

    return data + bytes([n]) * n

    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
