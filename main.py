import os

from mistralai.client import Mistral


def main() -> None:
    client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])
    response = client.chat.complete(
        model="mistral-5-0-flash",
        messages=[
            {"role": "user", "content": "Hello, Mistral! Reply in one sentence."},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
