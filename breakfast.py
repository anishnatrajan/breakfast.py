import os
from langchain_openai import ChatOpenAI


def main() -> None:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("Set OPENAI_API_KEY in your environment before running.")

    llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key)

    prompt = (
        "Give me exactly 5 healthy breakfast ideas. "
        "Format: numbered 1 to 5, one line each, no preamble or extra text."
    )

    response = llm.invoke(prompt)
    print(response.content)


if __name__ == "__main__":
    main()