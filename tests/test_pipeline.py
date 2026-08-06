"""Smoke tests for the simplified RAG modules."""

from DocumentLoader.loader_factory import doc
from TextSplitter.base_splitter import result


def test_loader_and_splitter_work() -> None:
    assert doc is not None, "loader should create a document"
    assert result, "splitter should produce at least one chunk"
