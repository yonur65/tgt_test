from agent import ThoughtfulAgent

def test_agent():
    print("Initializing Agent...")
    agent = ThoughtfulAgent()
    
    # Test Case 1: Exact Match (or close to it)
    print("\nTest 1: Asking about EVA (Exact check)")
    query1 = "What does the eligibility verification agent (EVA) do?"
    response1 = agent.get_response(query1)
    print(f"Query: {query1}")
    print(f"Response: {response1}")
    assert "EVA automates" in response1, "Failed to get correct response for EVA"

    # Test Case 2: Fuzzy Match
    print("\nTest 2: Asking about PHIL (Fuzzy check)")
    query2 = "Tell me how PHIL works?"
    response2 = agent.get_response(query2)
    print(f"Query: {query2}")
    print(f"Response: {response2}")
    assert "PHIL automates" in response2, "Failed to get correct response for PHIL"

    # Test Case 3: Fallback (No API Key)
    print("\nTest 3: Asking unknown question (Fallback check)")
    query3 = "What is the capital of France?"
    response3 = agent.get_response(query3)
    print(f"Query: {query3}")
    print(f"Response: {response3}")
    assert "I don't have an answer" in response3, "Failed to fallback correctly"

    print("\nAll tests passed!")

if __name__ == "__main__":
    test_agent()
