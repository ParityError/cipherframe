tag = hmac_sha256(mac_key, ciphertext)
    if n == 0 or n > BLOCK_SIZE:

        wrapped = encrypt(self._master, key, alias.encode())
