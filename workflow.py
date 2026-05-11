from typing import List

import logfire

from agents import ResearchAgents
from search import TechnicalSearch


DEFAULT_REQUEST = (
    "Compare DynamoDB vs MongoDB for a real-time IoT logging system with 100k writes/sec."
)


def parse_research_tasks(task_text: str) -> List[str]:
    tasks = []
    for line in task_text.splitlines():
        task = line.strip().lstrip("-*0123456789. ")
        if task:
            tasks.append(task)
    return tasks


class ResearchWorkflow:
    def __init__(self, agents: ResearchAgents, search: TechnicalSearch) -> None:
        self._agents = agents
        self._search = search

    async def run(self, request: str = DEFAULT_REQUEST) -> str:
        with logfire.span("manager: plan research tasks"):
            task_plan = await self._agents.manager.run(request)
            tasks = parse_research_tasks(task_plan.output)

        research_notes = []
        for task in tasks:
            with logfire.span("researcher: investigate task", task=task):
                source_notes = self._search.search(task)
                result = await self._agents.researcher.run(
                    self._research_prompt(request, task, source_notes)
                )
                research_notes.append(f"Task: {task}\n\n{result.output}")

        with logfire.span("technical writer: draft system design document"):
            final_document = await self._agents.technical_writer.run(
                self._writer_prompt(request, research_notes)
            )

        return final_document.output

    @staticmethod
    def _research_prompt(request: str, task: str, source_notes: str) -> str:
        return (
            f"User request:\n{request}\n\n"
            f"Research task:\n{task}\n\n"
            f"Source excerpts:\n{source_notes}"
        )

    @staticmethod
    def _writer_prompt(request: str, research_notes: List[str]) -> str:
        notes = "\n\n---\n\n".join(research_notes)
        return f"User request:\n{request}\n\nRaw research notes:\n\n{notes}"
