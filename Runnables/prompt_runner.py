"""Simple runnable example for prompts and parsers."""

from Prompts.simple_prompt import prompt_text
from OutputParsers.simple_parser import parser

sample_context = "LangChain is used to build RAG systems."

print(prompt_text.format(context=sample_context))
print(parser)
