"""Simple runnable example for QA prompt."""

from Prompts.qa_prompt import qa_prompt_text

question = "What is LangChain used for?"
context = "LangChain is used to build RAG systems."

print(qa_prompt_text.format(question=question, context=context))
