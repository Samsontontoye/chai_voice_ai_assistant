from app.agents.intent_router import classify_intent
from app.schemas.chat import ChatRequest, ChatResponse, Intent


async def process_message(
    request: ChatRequest,
) -> ChatResponse:

    intent = classify_intent(request.message)

    if intent == Intent.CLINICAL:

        return ChatResponse(
            message=request.message,
            intent=intent,
            response=(
                "The clinical guidance workflow has not "
                "been activated yet. No clinical advice "
                "has been generated. Please consult an "
                "appropriate qualified healthcare professional "
                "for patient-specific decisions."
            ),
            status="not_implemented",
            session_id=request.session_id,
        )

    if intent == Intent.OPERATIONAL:

        return ChatResponse(
            message=request.message,
            intent=intent,
            response=(
                "The operational intelligence workflow "
                "is being prepared. Inventory analytics "
                "will be available after database integration."
            ),
            status="not_implemented",
            session_id=request.session_id,
        )

    return ChatResponse(
        message=request.message,
        intent=Intent.UNKNOWN,
        response=(
            "I could not determine whether your question "
            "is clinical or operational. Please rephrase it."
        ),
        status="needs_clarification",
        session_id=request.session_id,
    )