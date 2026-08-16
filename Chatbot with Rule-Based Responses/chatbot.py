def get_response(user_input):

    user_input = user_input.lower().strip()

    # Greetings
    if any(word in user_input for word in [
        "hello", "hi", "hey", "hii", "good morning",
        "good afternoon", "good evening"
    ]):
        return "Hello! 👋 How can I help you today?"

    # User introduction
    elif "my name is" in user_input:
        return "Nice to meet you! 😊 It's great to know your name."

    # Asking chatbot's name
    elif "your name" in user_input or "who are you" in user_input:
        return "I am a Rule-Based AI Chatbot 🤖."

    # How are you
    elif "how are you" in user_input:
        return "I'm doing great! 😊 Thanks for asking."

    # User appreciation / positive response
    elif any(phrase in user_input for phrase in [
        "interesting",
        "sounds interesting",
        "that's interesting",
        "wow",
        "amazing",
        "great",
        "nice"
    ]):
        return "I'm glad you find it interesting! 😊 AI is a fascinating field with many real-world applications."

    # Help
    elif "help" in user_input:
        return "Sure! I can answer questions about AI, Python, my features, and basic conversations."

    # Capabilities
    elif "what can you do" in user_input or "features" in user_input:
        return "I can respond to greetings, answer basic questions, provide information about AI and Python, and handle simple conversations."

    # AI
    elif (
        "what is ai" in user_input
        or "what is artificial intelligence" in user_input
        or "artificial intelligence" in user_input
    ):
        return "Artificial Intelligence is the field of creating systems that can perform tasks that normally require human intelligence."

    # Machine Learning
    elif "machine learning" in user_input or "what is ml" in user_input:
        return "Machine Learning is a branch of AI that allows computers to learn patterns from data and make predictions or decisions."

    # Python
    elif "python" in user_input:
        return "Python is a popular programming language widely used for AI, Data Science, automation, and web development."

    # Data Science
    elif "data science" in user_input:
        return "Data Science combines statistics, programming, and machine learning to extract useful insights from data."

    # Thanks
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome! 😊 I'm always happy to help."

    # Goodbye
    elif any(word in user_input for word in [
        "bye", "goodbye", "see you"
    ]):
        return "Goodbye! 👋 Have a great day!"

    # Default response
    else:
        return "I'm sorry, I don't understand that yet. Try asking me something else!"