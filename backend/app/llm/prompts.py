from langchain.messages import HumanMessage


def build_prompt(query: str, context: list):
    content = []

    for chunk in context:
        meta = chunk[0]["metadata"]

        source = meta.get("source", "unknown")
        location = meta.get("pageno") or meta.get("paragraph_no") or "N/A"

        content.append(f"""Source - {source}
                    Location - {location}

                    content -
                    
                    {chunk[0]["text"]}
            """)

    return HumanMessage(f"\n Query: {query}" + "\n Context:\n" + "\n\n".join(content))
