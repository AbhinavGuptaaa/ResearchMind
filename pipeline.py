from agents import (build_reader_agent,build_search_agent,writer_chain,critic_chain)

def run_research_pipeline(topic: str) -> dict:

    state = {}

    # Search Agent Working
    print("\n" + "=" * 50)
    print("Step 1 - Search Agent is working...")
    print("=" * 50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({"messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = search_result["messages"][-1].content
    
    print("\nSearch Result:", state["search_results"])