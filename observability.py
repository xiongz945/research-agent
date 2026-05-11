import logfire

from config import Settings


def configure_observability(settings: Settings) -> None:
    logfire.configure(
        send_to_logfire="if-token-present",
        service_name="research-agent",
    )
    logfire.instrument_pydantic_ai(
        include_content=settings.logfire_include_content,
    )
