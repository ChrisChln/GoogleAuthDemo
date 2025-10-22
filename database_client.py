from pymongo import MongoClient
from datetime import datetime

class DatabaseClient:
    def __init__(self, uri):
        self.client = MongoClient(uri)
        self.db = self.client["translatar_demo"]
        self.users = self.db["users"]

    def create_or_update_user(self, profile):
        """Create or update a user based on Google profile information."""
        existing = self.users.find_one({"google_id": profile["id"]})
        if existing:
            self.users.update_one(
                {"_id": existing["_id"]},
                {"$set": {"email": profile["email"], "name": profile.get("name", "")}}
            )
            return existing
        else:
            new_user = {
                "google_id": profile["id"],
                "email": profile["email"],
                "name": profile.get("name", ""),
                "created_at": datetime.utcnow(),
                "settings": {
                    "subtitleFontSize": 18,
                    "subtitleColor": "#FFFFFF",
                    "defaultTargetLanguage": "fr"
                }
            }
            result = self.users.insert_one(new_user)
            new_user["_id"] = result.inserted_id
            return new_user