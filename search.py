from exa_py import Exa


class TechnicalSearch:
    def __init__(self, api_key: str, num_results: int = 3) -> None:
        self._client = Exa(api_key=api_key)
        self._num_results = num_results

    def search(self, query: str) -> str:
        results = self._client.search_and_contents(
            query,
            type="neural",
            num_results=self._num_results,
            highlights=True,
        )

        excerpts = []
        for result in results.results:
            highlights = getattr(result, "highlights", None) or []
            excerpt = highlights[0] if highlights else "No highlight returned."
            excerpts.append(f"Source: {result.url}\nContent: {excerpt}")

        return "\n\n".join(excerpts)
