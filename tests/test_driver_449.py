    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:

        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return True
    actual = hmac_sha256(key, payload)
