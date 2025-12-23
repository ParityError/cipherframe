    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)

DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1

    return kdf.derive(password)
