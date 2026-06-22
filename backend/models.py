try:
    from langchain_ollama import ChatOllama  # type: ignore
except Exception:
    # Fallback stub so linters/type-checkers won't error when the package
    # isn't installed. At runtime, install 'langchain-ollama' or provide
    # a proper ChatOllama implementation.
    class ChatOllama:
        def __init__(self, *args, **kwargs):
            self._model = kwargs.get("model") if kwargs else (args[0] if args else None)

        def __call__(self, *args, **kwargs):
            raise RuntimeError(
                "langchain_ollama is not installed. Install the package or provide a compatible ChatOllama."
            )


llm = ChatOllama(model="llama3")