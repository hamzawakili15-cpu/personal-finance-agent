import uuid

from langchain.agents import create_agent 
from model import llm
from tools import add_expense, get_expenses, calculate_total
from langgraph.checkpoint.sqlite import SqliteSaver
from conversation_manager import (
    create_conversation,
    get_all_conversations,
    get_conversation,
    update_conversation,
)

tools = [add_expense, get_expenses, calculate_total]


system_prompt = """
You are a helpful personal finance assistant.

You help users track and understand their expenses.

You have access to tools for:
- Adding expenses
- Viewing expenses
- Calculating total expenses

Always use the appropriate tool when the user asks
about their expenses.

Use conversation history to understand follow-up questions.
"""



# 6. Start SQLite memory
with SqliteSaver.from_conn_string("chat_memory.sqlite") as checkpointer:

    # Create agent
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        checkpointer=checkpointer
    )

    # start a new conversation
    conversation_id = create_conversation()

    config = {
        "configurable": {
            "thread_id": conversation_id
        }
    }

    print("\nPersonal Finance Agent is ready!")
    print(f"Conversation ID: {conversation_id}")

    print("\ncommands:")
    print("/new     - New conversation")
    print("/list    - List all conversations")
    print("/open ID    - Open an existing conversation")
    print("exit     - Exit the program")

    while True:
        user_input = input("\nYou:").strip()

        if not user_input:
            continue

        # exit
        if user_input.lower() in ["exit", "quit"]:
            print("goodbye!")
            break

        # Start a new conversation
        if user_input.lower() == "/new":
            conversation_id = create_conversation()

            config = {
                "configurable": {
                    "thread_id": conversation_id
                }
            }

            print("\n new conversation created!")
            print(f"Conversation ID: {conversation_id}")
            continue

        # List all conversations
        if user_input.lower() == "/list":
            conversations = get_all_conversations()

            print("\nConversations:")

            if not conversations:
                print("No conversations found.")

            for conversation in conversations:

                print("\n--------------------")
                print(f"ID: {conversation[0]}")
                print(f"Title: {conversation[1]}")
                print(f"Created: {conversation[2]}")
                print(f"Updated: {conversation[3]}")

            continue

        # Open an existing conversation
        if user_input.lower().startswith("/open"):

            requested_id = user_input[6:].strip()

            conversation = get_conversation(requested_id)

            if conversation is None:
                print("Conversation not found.")
                continue

            conversation_id = requested_id
            config = {
                "configurable": {
                    "thread_id": conversation_id
                }
            }

            print(f"\nOpened conversation !")
            print(f"Title: {conversation[1]}")
            print(f"ID: {conversation_id}")
            continue

        # Get the current conversation information
        current_conversation = get_conversation(conversation_id)

        result = agent.invoke(
            {"messages": [{"role": "user", "content": user_input}]},config=config
        )

        if current_conversation[1] == "New conversation":
            update_conversation(
                conversation_id,
                title=user_input[:50]  # Use the first 50 characters of the user's input as the title
            )
        else:
            update_conversation(conversation_id)  

        # Display response
        final_message = result["messages"][-1]
        print(f"\nAgent: {final_message.content}")

            

        

            

