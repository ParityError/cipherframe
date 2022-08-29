with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


    return hmac.new(key, payload, hashlib.sha256).digest()

