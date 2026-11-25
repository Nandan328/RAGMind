from app.pipeline import Pipeline


def test_load_pdf():
    pipeline = Pipeline()

    pipeline.add_document("data/openai.pdf", "openai")

    while True:
        query = input("Enter your Query\n")
        if query.strip().lower() in ["exit", "quit", "q"]:
            break
        result = pipeline.ask(query)
        print(result)


if __name__ == "__main__":
    test_load_pdf()
