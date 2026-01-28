import random

class Game():
    def __init__(self, champions):
        self.champions = champions
        self.secret = self.pick_secret()
        self.guess = None
        self.found = False
        self.guessed = []
    
    def pick_secret(self):
         return random.choice(list(self.champions.values()))
    
    def make_guess(self, name):
        if name not in self.champions:
            raise ValueError("Champion inconnu")

        self.guess = self.champions[name]

        self.guessed.append(name)

        result = self.compare()

        if self.guess.name == self.secret.name:
            self.found = True

        return result
        
    
    def compare_list(self, guess, secret):
        guess_set = set(guess)
        secret_set = set(secret)

        if guess_set == secret_set:
            return "green"
        if guess_set & secret_set:
            return "orange"
        return "red"

        
    
    def compare(self):
        return {
        "name": self.guess.name,
        "gender": [self.guess.gender == self.secret.gender, self.guess.gender],
        "region": [self.compare_list(self.guess.region, self.secret.region), self.guess.region],
        "attack_type": [self.guess.attack_type == self.secret.attack_type, self.guess.attack_type],
        "lane": [self.compare_list(self.guess.lane, self.secret.lane), self.guess.lane],
        "genre": [self.compare_list(self.guess.genre, self.secret.genre),self.guess.genre],
        "release": [(
            "after" if self.guess.release < self.secret.release
            else "before" if self.guess.release > self.secret.release
            else "equal"
        ), self.guess.release],
        "skincount": [(
            "after" if self.guess.skincount < self.secret.skincount
            else "before" if self.guess.skincount> self.secret.skincount
            else "equal"
        ), self.guess.skincount]
    }