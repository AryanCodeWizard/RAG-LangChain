"""Simple chat model example."""

from config import get_env, logger

model_name = get_env("CHAT_MODEL", "gemini-2.0-flash")
logger.info("Chat model ready: %s", model_name)
print(model_name)
