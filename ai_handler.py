import logging

# Configure basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def query_pinecone(query: str) -> str:
    """
    Mock function to simulate querying Pinecone for relevant 'Pro-Tips'.
    In a real implementation, this would connect to a Pinecone index,
    embed the query, and retrieve the top k matches.
    """
    logger.info(f"Mock Pinecone Query: '{query}'")

    # Mocking some retrieved context based on knowledge_base.txt
    if "run" in query.lower() or "flapper" in query.lower():
        return "Pro-Tip: Checking a Flapper - If your toilet is constantly running, it might be a bad flapper. Turn off the water supply, drain the tank, and inspect the rubber flapper at the bottom for warping or debris."
    elif "plunge" in query.lower() or "toilet" in query.lower():
        return "Pro-Tip: Plunging a Toilet - Before calling us, try plunging with a flange plunger. Ensure the water covers the cup, create a tight seal, and push/pull forcefully to break the clog."
    elif "drain" in query.lower() or "clog" in query.lower():
        return "Pro-Tip: Clearing a Slow Drain - Avoid harsh chemicals! Try pouring a mixture of 1/2 cup baking soda followed by 1/2 cup vinegar down the drain. Wait 15 minutes, then flush with boiling water."
    else:
        return "No specific Pro-Tip found for this issue."


def generate_openai_response(context: str, user_query: str) -> str:
    """
    Mock function to simulate generating a response using OpenAI.
    In a real implementation, this would format the context and user query
    into a prompt and call the OpenAI API.
    """
    logger.info(f"Mock OpenAI generation for query: '{user_query}' with context: '{context}'")

    # Mocking an LLM response
    response = (
        f"I found some information that might help you save money before scheduling a visit:\n\n"
        f"{context}\n\n"
        f"If this doesn't resolve your issue, I'd be happy to help you schedule a service call. "
        f"Would you like to schedule?"
    )
    return response
