from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
    return compare_digest(a, b)
class KeyStore:
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
