import openai

class AIBot:
    def __init__(self, api_key):
        openai.api_key = api_key

    def get_response(self, user_input):
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_input}]
        )
        return response.choices[0].message['content']

if __name__ == '__main__':
    bot = AIBot(api_key='your_api_key_here')
    print("AI Bot is ready to chat!")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            break
        response = bot.get_response(user_input)
        print(f"AI: {response}")