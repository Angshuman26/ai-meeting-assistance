# Actionable items, decisions, questions — with chunking for large transcripts

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os


# ── Config ────────────────────────────────────────────────────────────────────

CHUNK_SIZE    = 3000   # characters per chunk (~750–900 tokens)
CHUNK_OVERLAP = 200    # overlap so context isn't lost at boundaries


# ── Shared helpers ─────────────────────────────────────────────────────────────

def get_llm():
    return ChatMistralAI(
        model="mistral-small-latest",
        mistral_api_key=os.getenv("MISTRAL_API_KEY"),
        temperature=0.2,
    )


def build_chain(system_prompt: str):
    llm = get_llm()
    return (
        RunnablePassthrough()
        | RunnableLambda(lambda x: {"text": x})
        | ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{text}"),
        ])
        | llm
        | StrOutputParser()
    )


def chunk_transcript(transcript: str) -> list[str]:
    """Split a long transcript into overlapping chunks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],  # prefer sentence/line breaks
    )
    return splitter.split_text(transcript)


def process_in_chunks(transcript: str, extraction_fn, consolidation_prompt: str) -> str:
    """
    Generic pipeline:
      1. Chunk the transcript.
      2. Run extraction_fn on each chunk.
      3. Consolidate all per-chunk results into one clean list.
    """
    chunks = chunk_transcript(transcript)

    if len(chunks) == 1:
        # No chunking needed — run directly
        return extraction_fn(transcript)

    # Step 1: extract from each chunk
    per_chunk_results = []
    for i, chunk in enumerate(chunks, 1):
        result = extraction_fn(chunk)
        per_chunk_results.append(f"[Chunk {i}/{len(chunks)}]\n{result}")

    combined_raw = "\n\n".join(per_chunk_results)

    # Step 2: consolidate/deduplicate across chunks
    consolidation_chain = build_chain(consolidation_prompt)
    return consolidation_chain.invoke(combined_raw)


# ── Extraction functions ───────────────────────────────────────────────────────

def _extract_action_items_from_chunk(chunk: str) -> str:
    chain = build_chain(
        "You are an expert meeting analyst. From the meeting transcript excerpt, "
        "extract all action items. For each provide:\n"
        "- Task description\n"
        "- Owner (who is responsible)\n"
        "- Deadline (if mentioned, else write 'Not specified')\n\n"
        "Format as a numbered list. If none found say 'No action items found.'"
    )
    return chain.invoke(chunk)


def _extract_key_decisions_from_chunk(chunk: str) -> str:
    chain = build_chain(
        "You are an expert meeting analyst. From the meeting transcript excerpt, "
        "extract all key decisions made. Format as a numbered list. "
        "If none found say 'No key decisions found.'"
    )
    return chain.invoke(chunk)


def _extract_questions_from_chunk(chunk: str) -> str:
    chain = build_chain(
        "From the meeting transcript excerpt, extract all unresolved questions "
        "or topics needing follow-up. Format as a numbered list. "
        "If none found say 'No open questions found.'"
    )
    return chain.invoke(chunk)


# ── Public API ─────────────────────────────────────────────────────────────────

def extract_action_items(transcript: str) -> str:
    return process_in_chunks(
        transcript,
        extraction_fn=_extract_action_items_from_chunk,
        consolidation_prompt=(
            "You are given action items extracted from different chunks of the same "
            "meeting transcript. Merge them into a single, deduplicated numbered list. "
            "Remove duplicates or near-duplicates. Keep: task description, owner, deadline. "
            "If nothing was found across all chunks, say 'No action items found.'"
        ),
    )


def extract_key_decisions(transcript: str) -> str:
    return process_in_chunks(
        transcript,
        extraction_fn=_extract_key_decisions_from_chunk,
        consolidation_prompt=(
            "You are given key decisions extracted from different chunks of the same "
            "meeting transcript. Merge them into a single, deduplicated numbered list. "
            "Remove duplicates or near-duplicates. "
            "If nothing was found across all chunks, say 'No key decisions found.'"
        ),
    )


def extract_questions(transcript: str) -> str:
    return process_in_chunks(
        transcript,
        extraction_fn=_extract_questions_from_chunk,
        consolidation_prompt=(
            "You are given unresolved questions extracted from different chunks of the same "
            "meeting transcript. Merge them into a single, deduplicated numbered list. "
            "Remove duplicates or near-duplicates. "
            "If nothing was found across all chunks, say 'No open questions found.'"
        ),
    )