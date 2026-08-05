import litellm


def remove_cache_breakpoint(messages):
    """
    Remove CrewAI's cache_breakpoint field from all messages
    before they are sent to Groq.
    """
    if not messages:
        return messages

    cleaned_messages = []

    for message in messages:
        if isinstance(message, dict):
            message = dict(message)
            message.pop("cache_breakpoint", None)

        cleaned_messages.append(message)

    return cleaned_messages


# Save original LiteLLM functions
_original_completion = litellm.completion
_original_acompletion = litellm.acompletion


def patched_completion(*args, **kwargs):
    if "messages" in kwargs:
        kwargs["messages"] = remove_cache_breakpoint(
            kwargs["messages"]
        )

    return _original_completion(*args, **kwargs)


async def patched_acompletion(*args, **kwargs):
    if "messages" in kwargs:
        kwargs["messages"] = remove_cache_breakpoint(
            kwargs["messages"]
        )

    return await _original_acompletion(*args, **kwargs)


# Apply patches
litellm.completion = patched_completion
litellm.acompletion = patched_acompletion