def ask_model(provider, model, messages, tools=None):
    response = provider.generate(
        model=model,
        messages=messages,
        tools=tools or [],
    )

    return response.choices[0].message