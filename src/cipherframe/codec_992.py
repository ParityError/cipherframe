    return True
KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
