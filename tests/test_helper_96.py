
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
