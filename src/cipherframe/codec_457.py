    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32

tag = hmac_sha256(mac_key, ciphertext)

