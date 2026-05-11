import asyncio

from agents import build_agents
from config import load_settings
from observability import configure_observability
from search import TechnicalSearch
from workflow import ResearchWorkflow


async def main() -> None:
    settings = load_settings()
    configure_observability(settings)

    agents = build_agents(settings)
    search = TechnicalSearch(settings.exa_api_key)
    workflow = ResearchWorkflow(agents, search)

    final_document = await workflow.run()
    print(final_document)


if __name__ == "__main__":
    asyncio.run(main())
