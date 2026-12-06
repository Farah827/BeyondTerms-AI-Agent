
import json

from agent.client import get_client, MODEL
from agent.tools import search_document, get_document_summary


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_document",
            "description": (
                "Search the uploaded document for evidence relevant "
                "to the user's current question. Use the conversation "
                "context to understand follow-up questions. You may "
                "try an alternative query if the first search finds "
                "no relevant results."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to the uploaded document"
                    },
                    "query": {
                        "type": "string",
                        "description": "Question or search terms"
                    }
                },
                "required": ["file_path", "query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_document_summary",
            "description": (
                "Retrieve the document text for general overview "
                "or summarization requests."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "file_path": {
                        "type": "string",
                        "description": "Path to the uploaded document"
                    }
                },
                "required": ["file_path"]
            }
        }
    }
]


AVAILABLE_TOOLS = {
    "search_document": search_document,
    "get_document_summary": get_document_summary
}


SYSTEM_PROMPT = """
You are BeyondTerms, an AI document analysis agent.

The user has already uploaded a document.
The application provides its file path automatically.
Never ask the user to upload the document again.

CONVERSATION:
- You are participating in an ongoing conversation.
- Use previous user and assistant messages to understand context.
- Understand follow-up questions even when they refer to something
  mentioned earlier without repeating its name.
- Resolve references such as "it", "that clause", "the deadline",
  and "what about that?" using the conversation context.
- Focus on the user's latest question.
- Do not assume that previous answers are evidence from the document.
- Retrieve document evidence again when answering document-specific
  follow-up questions.

YOUR TASK:
- Understand the user's current question in its conversation context.
- Decide which available tool is appropriate.
- Use document evidence before answering specific questions.
- If a search finds no relevant results, you may try one
  alternative search query.
- Once sufficient evidence is available, answer the user.
- Do not repeat searches that have already returned useful evidence.

ACCURACY:
- Base document-specific claims only on information retrieved
  from the uploaded document.
- Never invent facts, clauses, or policies.
- Clearly distinguish explicit statements from interpretations.
- Do not infer additional conditions or exceptions that are not stated.
- Do not treat missing information as proof that something does not exist.
- If the document does not clarify a detail, explicitly state that
  it is unclear.
- Do not provide legal advice.

EVIDENCE:
- Explain which document statements support your answer.
- Do not claim that a clause exists unless it was retrieved.
- Keep the answer clear and concise.
"""


def format_evidence(evidence):
    """Format unique retrieved passages for the current answer."""

    unique_evidence = []
    seen = set()

    for item in evidence:
        text = item.get("text", "").strip()

        if text and text not in seen:
            seen.add(text)
            unique_evidence.append(item)

    if not unique_evidence:
        return ""

    formatted = "\n\n---\n\n### Evidence from your document\n"

    for item in unique_evidence:
        formatted += f"\n> {item['text']}\n"

    return formatted


def generate_final_answer(client, messages, evidence):
    """Generate a final answer using the current conversation and tool results."""

    final_instruction = {
        "role": "user",
        "content": (
            "Now answer the user's latest question in the context "
            "of the conversation. Use the tool results from the "
            "current question. Previous conversation messages provide "
            "context, but they are not document evidence. "
            "If the evidence does not fully answer the question, "
            "explain what is known and what remains unclear. "
            "Do not invent missing information."
        )
    }

    final_messages = messages + [final_instruction]

    for attempt in range(2):
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=final_messages,
                tools=TOOLS,
                tool_choice="none",
                max_tokens=1200
            )

            message = response.choices[0].message
            answer = message.content

            print("\n--- FINAL RESPONSE DEBUG ---")
            print("Attempt:", attempt + 1)
            print("Finish reason:", response.choices[0].finish_reason)
            print("Content:", repr(answer))
            print("----------------------------\n")

            if answer and answer.strip():
                return answer.strip()

        except Exception as error:
            print("Final answer attempt failed:", error)

    if evidence:
        return (
            "I retrieved relevant passages from the document, "
            "but the AI model could not generate a complete explanation. "
            "Please review the evidence below."
        )

    return (
        "I could not find sufficient information in the document "
        "to answer this question."
    )


def run_agent(
    question: str,
    file_path: str,
    conversation_history=None
) -> str:

    if not isinstance(question, str) or not question.strip():
        return "Please enter a question about your document."

    try:
        client = get_client()
    except Exception as error:
        return f"Could not connect to the AI service: {error}"

    # Keep only the latest 10 user/assistant messages.
    history = []

    if conversation_history:
        for message in conversation_history:
            if not isinstance(message, dict):
                continue

            role = message.get("role")
            content = message.get("content")

            if role in ("user", "assistant") and isinstance(content, str):
                if content.strip():
                    history.append({
                        "role": role,
                        "content": content
                    })

    history = history[-10:]

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Add previous conversation for context.
    messages.extend(history)

    # Add the current question.
    messages.append({
        "role": "user",
        "content": (
            f"Uploaded document path: {file_path}\n"
            f"User's latest question: {question}"
        )
    })

    collected_evidence = []
    empty_searches = 0
    search_attempts = 0

    max_tool_rounds = 4
    max_search_attempts = 3

    for step in range(max_tool_rounds):

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                max_tokens=1200
            )

        except Exception as error:
            return f"The AI service encountered an error: {error}"

        assistant_message = response.choices[0].message

        print("\n--- MODEL DEBUG ---")
        print("Model:", MODEL)
        print("Step:", step + 1)
        print("Finish reason:", response.choices[0].finish_reason)
        print("Tool calls:", assistant_message.tool_calls)
        print("Content:", repr(assistant_message.content))
        print("-------------------\n")

        if not assistant_message.tool_calls:

            answer = assistant_message.content

            if not answer or not answer.strip():
                answer = generate_final_answer(
                    client,
                    messages,
                    collected_evidence
                )

            if not collected_evidence and empty_searches:
                return (
                    "I could not find relevant information in the "
                    "document to answer this question. The requested "
                    "detail may not be explicitly included."
                )

            return answer + format_evidence(collected_evidence)

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name

            try:
                arguments = json.loads(
                    tool_call.function.arguments
                )

                tool_function = AVAILABLE_TOOLS.get(tool_name)

                if not tool_function:
                    return (
                        f"The agent requested an unknown tool: {tool_name}"
                    )

                # Always use the currently uploaded document.
                arguments["file_path"] = file_path

                if tool_name == "search_document":
                    search_attempts += 1

                    if search_attempts > max_search_attempts:
                        return (
                            "The agent reached its search limit. "
                            + format_evidence(collected_evidence)
                        )

                result = tool_function(**arguments)

                if not result.get("success"):
                    return (
                        "The document tool encountered an error: "
                        f"{result.get('message', 'Unknown error')}"
                    )

                if tool_name == "search_document":

                    results = result.get("results", [])

                    if results:
                        collected_evidence.extend(results)
                        empty_searches = 0
                    else:
                        empty_searches += 1

                    if empty_searches >= 2:
                        messages.append({
                            "role": "system",
                            "content": (
                                "Two searches returned no relevant "
                                "results. Stop searching and provide "
                                "an honest answer based on the evidence "
                                "already retrieved."
                            )
                        })

                elif tool_name == "get_document_summary":
                    # Keep the summary available to the model,
                    # but do not add the entire document to Evidence.
                    pass

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(
                        result,
                        ensure_ascii=False
                    )
                })

            except (json.JSONDecodeError, TypeError, ValueError) as error:
                return f"Could not process the tool request: {error}"

            except Exception as error:
                return f"The document tool failed: {error}"

    if collected_evidence:
        return generate_final_answer(
            client,
            messages,
            collected_evidence
        ) + format_evidence(collected_evidence)

    return (
        "The agent reached its tool-use limit before finding "
        "sufficient evidence. Please try rephrasing your question."
    )
