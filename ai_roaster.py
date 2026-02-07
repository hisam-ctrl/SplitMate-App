import random

# Sarcastic roasts - can integrate OpenAI later
ROASTS = [
    "💸 Wow, you're literally funding everyone's vacation. You're basically a ATM with feelings.",
    "😒 Breaking news: {username} has become the group's personal piggy bank.",
    "🤑 Your bank account: a horror movie. Your friends' bank accounts: a comedy.",
    "💔 Even your money is trying to leave you.",
    "{username}, you're so generous, your wallet filed for divorce.",
    "🎭 Plot twist: {username} wasn't trying to be generous, they just can't do math.",
    "😤 Your balance sheet looks like a sad emoji feeling.",
    "📉 {username}'s financial graph: straight down, like a rollercoaster designed by a sadist.",
    "💀 Your debt level: existential crisis incoming.",
    "🚨 Alert: {username}'s wallet is in critical condition.",
]

def generate_roast(username: str) -> str:
    """Generate a random sarcastic roast"""
    roast = random.choice(ROASTS)
    return roast.format(username=username)