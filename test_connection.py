
from agent.client import get_client, MODEL


def main():
    try:
        client = get_client()

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": "Say: BeyondTerms connection successful!"
                }
            ],
            max_tokens=50,
        )

        print("Model:", response.model)
        print("Response:", response.choices[0].message.content)

    except Exception as error:
        print("Connection failed:", error)


if __name__ == "__main__":
    main()
