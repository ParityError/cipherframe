    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)

    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
        if len(key) != KEY_LEN:

        raise ValueError('invalid padding')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
