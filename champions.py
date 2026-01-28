class Champion():
    def __init__(self, name, title, genre, gender, ressource, skincount, release, region, lane, attacktype):
        self.name = name
        self.title = title
        self.genre = genre
        self.gender = gender
        self.ressource = ressource
        self.skincount = skincount
        self.release = release
        self.region = region
        self.lane = lane
        self.attack_type = attacktype

    def to_dict(self):
        return {
            "name": self.name,
            "title": self.title,
            "genre": self.genre,
            "gender": self.gender,
            "resource": self.ressource,
            "skinCount": self.skincount,
            "releaseDate": self.release,
            "region": self.region,
            "lane": self.lane,
            "attackType": self.attack_type,
        }