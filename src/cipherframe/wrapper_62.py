tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


import struct
