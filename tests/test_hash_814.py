class CipherSuite:
import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        return encrypt(self._key, plaintext, aad)
