from dataclasses import dataclass

from pydantic_ai import Agent
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from config import Settings


RESEARCHER_PROMPT = (
    "You are a Senior Staff Research Engineer. Your job is to research "
    "and compare technical stacks using the provided source excerpts. "
    "Produce raw but well-organized technical findings with benchmarks, "
    "architecture trade-offs, risks, and source URLs when available."
)

TECHNICAL_WRITER_PROMPT = (
    "You are a Principal Technical Writer specializing in system design documents. "
    "Transform raw research notes into a polished professional System Design document. "
    "Use clear sections, concise trade-off analysis, explicit assumptions, risks, "
    "and a final recommendation."
)

MANAGER_PROMPT = (
    "You are the Lead Architect. Break down the user's request into research tasks, "
    "one task per line. Return only the task list, with no introduction or conclusion."
)


@dataclass(frozen=True)
class ResearchAgents:
    manager: Agent
    researcher: Agent
    technical_writer: Agent


def build_model(settings: Settings) -> OpenAIChatModel:
    return OpenAIChatModel(
        settings.deepseek_model,
        provider=OpenAIProvider(
            base_url=settings.deepseek_base_url,
            api_key=settings.deepseek_api_key,
        ),
    )


def build_agents(settings: Settings) -> ResearchAgents:
    model = build_model(settings)
    return ResearchAgents(
        manager=Agent(model=model, system_prompt=MANAGER_PROMPT),
        researcher=Agent(model=model, system_prompt=RESEARCHER_PROMPT),
        technical_writer=Agent(model=model, system_prompt=TECHNICAL_WRITER_PROMPT),
    )
