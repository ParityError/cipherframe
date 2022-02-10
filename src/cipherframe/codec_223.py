    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
    return sha256(public_key).hexdigest()[:32]


    n = data[-1]
