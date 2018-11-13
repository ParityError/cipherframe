from cryptography.hazmat.primitives.kdf.hkdf import HKDF
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
        raise InvalidSignature('mac mismatch')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
