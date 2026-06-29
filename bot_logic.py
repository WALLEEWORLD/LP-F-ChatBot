from ai_handler import query_pinecone, generate_openai_response
import logging

logger = logging.getLogger(__name__)

# Constants
EMERGENCY_NUMBER = "(702) 254-1908"
FIRE_LIABILITY_WARNING = (
    "For liability and safety reasons, we DO NOT provide any DIY advice or troubleshooting "
    "for fire protection systems. Please schedule a certified technician for assistance."
)

def process_message(message: str) -> str:
    """
    Processes the incoming message based on strict menu routing logic.
    Expected menu options or implied intent:
    1. Plumbing
    2. Fire
    3. Emergency
    """
    message_lower = message.lower()

    # 3. Emergency: All emergency queries must immediately respond with 24/7 dispatch number
    if "emergency" in message_lower or "urgent" in message_lower or "3" in message_lower.split():
        logger.info("Routing to EMERGENCY")
        return f"If this is an emergency, please call our 24/7 dispatch number immediately: {EMERGENCY_NUMBER}."

    # 2. Fire: Fire protection inquiries NEVER give DIY advice due to liability; they only route to scheduling.
    elif "fire" in message_lower or "sprinkler" in message_lower or "alarm" in message_lower or "2" in message_lower.split():
        logger.info("Routing to FIRE")
        return f"{FIRE_LIABILITY_WARNING}\n\nWould you like me to help you schedule a service appointment?"

    # 1. Plumbing: Plumbing inquiries can use an LLM to search Pinecone for "Pro-Tips" before scheduling.
    elif "plumb" in message_lower or "toilet" in message_lower or "drain" in message_lower or "leak" in message_lower or "1" in message_lower.split():
        logger.info("Routing to PLUMBING")
        context = query_pinecone(message_lower)
        response = generate_openai_response(context, message_lower)
        return response

    else:
        # Default menu
        logger.info("Providing MAIN MENU")
        return (
            "Welcome to Lange Plumbing & Fire Protection!\n"
            "Please select an option by replying with the number or keyword:\n"
            "1. Plumbing - For general plumbing issues or tips\n"
            "2. Fire - For fire protection system service\n"
            "3. Emergency - For immediate 24/7 assistance"
        )
