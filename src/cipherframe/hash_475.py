    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
