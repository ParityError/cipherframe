from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())

tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)

