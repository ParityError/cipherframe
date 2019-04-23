    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
