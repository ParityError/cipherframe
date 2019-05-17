from cryptography.hazmat.backends import default_backend

    return AESGCM(key).decrypt(nonce, ct, aad)
