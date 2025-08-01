from models import Conversation
from uuid import uuid4
from datetime import datetime


def start_new_conversation(host: str, host_is_bot: bool, guest: str, guest_is_bot: bool) -> Conversation:
    """
    Starts a new conversation and returns the conversation UUID.

    :param host: The name of the host
    :param host_is_bot: Whether the host is a bot
    :param guest: The name of the guest agent
    :param guest_is_bot: Whether the guest is a bot

    :return: Conversation object
    """
    conversation = Conversation(
        uuid=str(uuid4()),
        created_at=str(datetime.now().strftime('%Y-%m-%d @ %H:%M')),
        last_active=str(datetime.now().strftime('%Y-%m-%d @ %H:%M')),
        host=host,
        host_is_bot=host_is_bot,
        guest=guest,
        guest_is_bot=guest_is_bot,
        turns=[]
    )
    
    print(f"New conversation {conversation.uuid} started!")

    return conversation


def format_chat_history(chat_history: list):
    """
    Formats the chat history for display.
    """
    # Join the strings in the list
    formatted_history = ''.join(chat_history)
    
    # Optional: Replace consecutive newlines with a single newline
    formatted_history = formatted_history.replace('\n\n', '\n')

    return formatted_history


def split_corpus_into_chunks(corpus, chunk_size=100, overlap=50):
    tokens = corpus.split()
    chunks = []
    start = 0

    while start < len(tokens):
        end = start + chunk_size
        chunks.append(' '.join(tokens[start:end]))
        start += (chunk_size - overlap)

    return chunks