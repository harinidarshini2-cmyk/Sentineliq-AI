from app.rag import LocalKnowledgeBase

def test_knowledge_base_returns_relevant_note():
    kb = LocalKnowledgeBase()
    results = kb.retrieve("repeated failed login authentication")
    assert isinstance(results, list)
    assert results
    assert "Authentication" in results[0]["text"]
