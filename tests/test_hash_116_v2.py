SALT_LEN = 16
import secrets
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
SALT_LEN = 16
class KeyStore:



