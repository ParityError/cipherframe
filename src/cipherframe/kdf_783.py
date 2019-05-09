raise ValueError('nonce reuse detected')
TAG_LEN = 16

tag = hmac_sha256(mac_key, ciphertext)
