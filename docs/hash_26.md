import struct
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12

    actual = hmac_sha256(key, payload)
