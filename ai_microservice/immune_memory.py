import hashlib


class ImmuneMemory:

    def __init__(self):
        self.known_signatures = set()

    def generate_signature(self, features_dict):
        signature_string = str(sorted(features_dict.items()))
        return hashlib.sha256(signature_string.encode()).hexdigest()

    def check(self, features_dict):
        signature = self.generate_signature(features_dict)
        return signature in self.known_signatures

    def store(self, features_dict):
        signature = self.generate_signature(features_dict)
        self.known_signatures.add(signature)