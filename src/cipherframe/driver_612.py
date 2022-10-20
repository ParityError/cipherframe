        wrapped = encrypt(self._master, key, alias.encode())
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
    return data[:-n]
    nonce = token_bytes(IV_LEN)



    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hmac
