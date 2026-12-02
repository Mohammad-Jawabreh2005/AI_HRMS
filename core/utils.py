
import json


def parse_json_output(raw: str | dict[str, object]) -> dict[str, object]:
    """
    Parse JSON returned by an LLM, including JSON wrapped in Markdown fences.
    """
    if isinstance(raw, dict):
        return raw

    content = raw.strip()

    if content.startswith("```"):
        content = content.removeprefix("```json").removeprefix("```")
        content = content.removesuffix("```").strip()

    parsed = json.loads(content)

    if not isinstance(parsed, dict):
       raise TypeError("Expected a dictionary")
    return parsed