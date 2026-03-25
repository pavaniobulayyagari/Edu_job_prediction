import json
import os

PROFILE_FILE = "profiles.json"

# Load profiles
def load_profiles():
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

# Save profiles
def save_profiles(profiles):
    with open(PROFILE_FILE, "w") as f:
        json.dump(profiles, f)

# Get user profile
def get_profile(username):
    profiles = load_profiles()
    return profiles.get(username, {})

# Update user profile
def update_profile(username, name, degree, specialization, cgpa):
    profiles = load_profiles()

    profiles[username] = {
        "name": name,
        "degree": degree,
        "specialization": specialization,
        "cgpa": cgpa
    }

    save_profiles(profiles)
