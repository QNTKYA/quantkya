import hashlib, json, urllib.error, urllib.request

class PaymentRequiredError(Exception):
    pass

class QuantKYAClient:
    def __init__(self, base_url="https://quantkya.pro", api_key=None, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    @staticmethod
    def solve_pow(challenge, prefix="0000"):
        n = 0
        while not hashlib.sha256(f"{challenge}:{n}".encode()).hexdigest().startswith(prefix):
            n += 1
        return str(n)

    def post(self, path, payload, api_key=None):
        h = {"Content-Type": "application/json"}
        k = api_key or self.api_key
        if k: h["X-API-Key"] = k
        req = urllib.request.Request(self.base_url + path, json.dumps(payload).encode(), h)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code == 402: raise PaymentRequiredError(e.read().decode())
            raise
