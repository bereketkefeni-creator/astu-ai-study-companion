def chunk_pages(
    pages: list[dict],
    chunk_size: int = 1000,
    chunk_overlap: int = 150
) -> list[dict]:
    """
    Divide extracted PDF pages into smaller text chunks.

    Each chunk preserves its source and page number.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative and smaller than chunk size."
        )

    chunks = []

    for page in pages:

        text = page["text"].strip()

        if not text:
            continue

        start = 0
        chunk_number = 1

        while start < len(text):

            end = min(start + chunk_size, len(text))

            # Try to avoid cutting in the middle of a sentence or paragraph.
            if end < len(text):
                minimum_boundary = start + int(chunk_size * 0.7)

                boundaries = [
                    text.rfind("\n\n", minimum_boundary, end),
                    text.rfind("\n", minimum_boundary, end),
                    text.rfind(". ", minimum_boundary, end),
                    text.rfind(" ", minimum_boundary, end),
                ]

                best_boundary = max(boundaries)

                if best_boundary != -1:
                    end = best_boundary + 1

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "chunk_id": (
                        f"{page['source']}_"
                        f"page_{page['page_number']}_"
                        f"chunk_{chunk_number}"
                    ),
                    "source": page["source"],
                    "page_number": page["page_number"],
                    "text": chunk_text
                })

                chunk_number += 1

            if end >= len(text):
                break

            # Calculate the next chunk's starting position.
            next_start = max(start + 1, end - chunk_overlap)

            # Avoid starting in the middle of a word.
            previous_space = text.rfind(" ", start, next_start)
            previous_newline = text.rfind("\n", start, next_start)

            word_boundary = max(previous_space, previous_newline)

            if word_boundary != -1:
                next_start = word_boundary + 1

            start = next_start

    return chunks