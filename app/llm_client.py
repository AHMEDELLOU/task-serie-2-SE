def chat(model, messages):
    # messages are Pydantic objects, not dicts
    last = messages[-1].content.lower()

    if "ai" in last:
        return "AI is the field of computer science that focuses on creating intelligent systems."

    if "hello" in last:
        return "Hello! I am a simple LLM API."

    return "mocked llm response"
