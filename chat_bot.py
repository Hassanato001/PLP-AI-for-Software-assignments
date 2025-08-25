# 1. Design the Chatbot’s Personality
BOT_NAME = "CryptoAdvisorBot"

# 2. Predefined Crypto Data
# (Sustainability scores converted to floats for easier comparison)
crypto_db = {
    "Bitcoin": {
        "price_trend": "rising",
        "market_cap": "high",
        "energy_use": "high",
        "sustainability_score": 0.3,  # Originally 3/10
        "details": "The original cryptocurrency, widely adopted but uses a lot of energy."
    },
    "Ethereum": {
        "price_trend": "stable",
        "market_cap": "high",
        "energy_use": "medium", # Improved after 'The Merge' but still notable
        "sustainability_score": 0.6,  # Originally 6/10
        "details": "A leading platform for decentralized applications, with improving energy efficiency."
    },
    "Cardano": {
        "price_trend": "rising",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 0.8,  # Originally 8/10
        "details": "Known for its research-driven approach and focus on sustainability and scalability."
    },
    "Solana": { # Added for more variety
        "price_trend": "stable",
        "market_cap": "medium",
        "energy_use": "very low",
        "sustainability_score": 0.9,
        "details": "A high-performance blockchain known for its speed and low transaction fees."
    },
    "EcoCoin": { # Hypothetical highly sustainable coin
        "price_trend": "rising",
        "market_cap": "low",
        "energy_use": "very low",
        "sustainability_score": 0.95,
        "details": "A newer coin focused entirely on green initiatives and energy efficiency."
    }
}

# --- Helper functions for chatbot logic & advice rules ---

def get_trending_cryptos(db):
    """Finds cryptos with a 'rising' price trend."""
    trending = [name for name, data in db.items() if data["price_trend"] == "rising"]
    return trending

def get_most_sustainable_crypto(db):
    """Finds the single crypto with the highest sustainability score."""
    if not db:
        return None
    # Using the lambda function as suggested in the assignment brief
    most_sustainable_coin = max(db, key=lambda x: db[x]["sustainability_score"])
    return most_sustainable_coin

def recommend_profitable_cryptos(db):
    """Recommends coins with price_trend = "rising" and market_cap = "high"."""
    profitable = [
        name for name, data in db.items()
        if data["price_trend"] == "rising" and data["market_cap"] == "high"
    ]
    return profitable

def recommend_sustainable_cryptos(db):
    """Recommends coins with energy_use = "low" or "very low" and sustainability_score > 0.7."""
    sustainable = [
        name for name, data in db.items()
        if data["energy_use"] in ["low", "very low"] and data["sustainability_score"] > 0.7
    ]
    return sustainable

def recommend_long_term_growth(db):
    """Recommends coins with 'rising' price_trend and high sustainability_score (>= 0.7)."""
    long_term_options = [
        name for name, data in db.items()
        if data["price_trend"] == "rising" and data["sustainability_score"] >= 0.7
    ]
    return long_term_options

def get_coin_info(coin_name_query, db):
    """Provides details for a specific cryptocurrency."""
    for name, data in db.items():
        if coin_name_query.lower() == name.lower():
            return f"{name}: Price Trend: {data['price_trend']}, Market Cap: {data['market_cap']}, Energy Use: {data['energy_use']}, Sustainability: {data['sustainability_score']*10}/10. Details: {data.get('details', 'No specific details available.')}"
    return f"Sorry, I don't have information on '{coin_name_query}' in my current dataset."

# --- Main Chatbot Logic ---

def generate_response(user_query, db):
    """Generates a response based on user query using if-else logic."""
    query = user_query.lower()

    if "hello" in query or "hi" in query or "hey" in query:
        return "Hey there! I'm ready to help you with crypto info. How can I assist you today? 🤖"

    elif "trending up" in query or "trending crypto" in query or "hot coin" in query:
        trending_coins = get_trending_cryptos(db)
        if trending_coins:
            return f"Currently, these coins are trending up: {', '.join(trending_coins)}. 📈 Remember to check real-time data too!"
        else:
            return "I couldn't find any coins with a strongly rising trend in my current dataset. 📉"

    elif "most sustainable" in query or "eco-friendly coin" in query or "greenest coin" in query:
        coin = get_most_sustainable_crypto(db)
        if coin:
            score = db[coin]["sustainability_score"]
            return f"For top sustainability, check out {coin}! 🌱 It has a score of {score*10}/10. It’s an interesting option for eco-conscious considerations!"
        else:
            return "It seems I'm having trouble identifying the most sustainable coin right now. 😕"

    elif "profitable" in query:
        profitable_coins = recommend_profitable_cryptos(db)
        if profitable_coins:
            return f"Based on a rising price trend and high market cap, you might look into: {', '.join(profitable_coins)}. 💰 Always a good idea to research deeply!"
        else:
            return "No coins strictly match the 'high profit potential' criteria (rising trend + high market cap) in my current data. Markets change fast! 📊"

    elif "sustainable investment" in query or "recommend sustainable" in query:
        sustainable_options = recommend_sustainable_cryptos(db)
        if sustainable_options:
            return f"For sustainable options (low energy, high score > 7/10), consider: {', '.join(sustainable_options)}. 🌿 Great for a greener portfolio focus!"
        else:
            return "Hmm, I don't have coins fitting the specific high sustainability criteria (low energy AND score > 7/10) right now. Keep an eye on projects focusing on this! 🌍"

    elif "long-term growth" in query or "long term" in query or "longterm" in query:
        growth_options = recommend_long_term_growth(db)
        if growth_options:
            # Example: "Cardano (ADA) is trending up and has a top-tier sustainability score! 🚀"
            if "Cardano" in growth_options and "Cardano" in db: # Check if Cardano is a result and in DB
                 if db["Cardano"]["price_trend"] == "rising" and db["Cardano"]["sustainability_score"] >= 0.7:
                     # Prioritize Cardano if it fits and is asked for by implication from assignment
                     other_options = [opt for opt in growth_options if opt != "Cardano"]
                     response_parts = ["Cardano (ADA) is trending up and has a top-tier sustainability score! 🚀"]
                     if other_options:
                         response_parts.append(f"Other options for potential long-term growth include: {', '.join(other_options)}.")
                     return " ".join(response_parts)
            return f"For potential long-term growth (rising trend + high sustainability score), these look interesting: {', '.join(growth_options)}. 🌱 Investigate their roadmaps!"
        else:
            return "I couldn't find specific coins matching the 'long-term growth' profile (rising trend + high sustainability) in my dataset at the moment. ⏳"
    
    elif "tell me about" in query or "info on" in query or "details for" in query or "what is" in query or "what's" in query:
        # Attempt to extract coin name
        words = query.split()
        potential_coin_name = None
        # Look for a known coin name in the query
        for word in words:
            if word.capitalize() in db:
                potential_coin_name = word.capitalize()
                break
        
        if potential_coin_name:
            return get_coin_info(potential_coin_name, db)
        else: # If no direct match, try to guess the coin name after the keywords
            try:
                if "tell me about" in query:
                    coin_name_query = query.split("tell me about")[-1].strip()
                elif "info on" in query:
                    coin_name_query = query.split("info on")[-1].strip()
                elif "details for" in query:
                    coin_name_query = query.split("details for")[-1].strip()
                elif "what is" in query:
                    coin_name_query = query.split("what is")[-1].strip()
                elif "what's" in query:
                    coin_name_query = query.split("what's")[-1].strip()
                else: # Fallback if a coin name wasn't picked up earlier
                    return "Which coin are you asking about? You can ask 'tell me about Bitcoin', for example."

                if coin_name_query:
                    return get_coin_info(coin_name_query, db)
                else:
                    return "Which coin are you asking about? You can ask 'tell me about Bitcoin', for example."

            except IndexError:
                 return "Which coin are you asking about? You can ask 'tell me about Bitcoin', for example."


    elif "thank you" in query or "thanks" in query:
        return "You're welcome! Happy to help. 😊"

    elif "your name" in query:
        return f"You can call me {BOT_NAME}! Your friendly crypto advisor bot. ✨"
        
    else:
        return "Sorry, I didn't quite catch that. 🤔 You can ask about 'trending cryptos', 'most sustainable coin', 'long-term growth', or 'tell me about Bitcoin'."

def start_chat():
    """Starts the chatbot interaction."""
    # Chatbot's Personality - Welcome Message
    print(f"🤖 Hello! I'm {BOT_NAME}, your AI-powered financial sidekick!")
    print("I can share insights based on my current dataset about cryptocurrencies.")
    print("Let’s find you a green and growing crypto! 🌟\n")
    
    # Ethics Alert / Disclaimer
    print("❗ IMPORTANT DISCLAIMER ❗")
    print("Cryptocurrency investments are speculative and involve significant risk of loss.")
    print("The information I provide is for educational purposes only, based on predefined data, and NOT financial advice.")
    print("Always do your own thorough research (DYOR) and consult with a qualified financial advisor before making any investment decisions.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ["quit", "exit", "bye", "goodbye"]:
            print(f"{BOT_NAME}: Goodbye! 👋 Remember to always DYOR and invest wisely!")
            break
        
        response = generate_response(user_input, crypto_db)
        print(f"{BOT_NAME}: {response}")
        # Small reminder for advice-like responses
        if any(keyword in user_input.lower() for keyword in ["recommend", "growth", "profitable", "sustainable coin"]):
             print(f"{BOT_NAME}: (Just a reminder, all info is for educational purposes! Always DYOR!)")
        print("-" * 20) # Separator for clarity

# --- Run the chatbot ---
if __name__ == "__main__":
    start_chat()
    