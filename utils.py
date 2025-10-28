def generate_hashtags(update):
    keywords = update.lower().split()
    tags = [f"#{word.capitalize()}" for word in keywords if len(word) > 4][:5]
    return " ".join(tags)

def add_call_to_action():
    return "Let’s connect and share insights! 🚀"