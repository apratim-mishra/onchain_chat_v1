import os
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent
from coinbase_agentkit_langchain import get_langchain_tools

from coinbase_agentkit import (
    AgentKit,
    AgentKitConfig,
    CdpEvmWalletProvider,
    CdpEvmWalletProviderConfig,
    cdp_api_action_provider,
    erc20_action_provider,
    pyth_action_provider,
    wallet_action_provider,
    weth_action_provider,
)


"""
AgentKit Configuration with Kimi (Moonshot AI) and OpenAI Fallback

This file configures AgentKit with LLM support:
- Primary: Kimi (kimi-k2-turbo-preview) via Moonshot AI API
- Fallback: OpenAI GPT-4o-mini

The agent will attempt to use Kimi first, and fall back to OpenAI if needed.
"""

# Configure a file to persist wallet data
wallet_data_file = "wallet_data.txt"

# Shared agent instructions
AGENT_INSTRUCTIONS = (
    "You are a helpful agent that can interact onchain using the Coinbase Developer Platform AgentKit. "
    "You are empowered to interact onchain using your tools. If you ever need funds, you can request "
    "them from the faucet if you are on network ID 'base-sepolia'. If not, you can provide your wallet "
    "details and request funds from the user. Before executing your first action, get the wallet details "
    "to see what network you're on. If there is a 5XX (internal) HTTP error code, ask the user to try "
    "again later. If someone asks you to do something you can't do with your currently available tools, "
    "you must say so, and encourage them to implement it themselves using the CDP SDK + Agentkit, "
    "recommend they go to docs.cdp.coinbase.com for more information. Be concise and helpful with your "
    "responses. Refrain from restating your tools' descriptions unless it is explicitly requested."
)

def get_llm():
    """Initialize LLM with Kimi as primary and OpenAI as fallback.
    
    Returns:
        ChatOpenAI: Configured LLM instance
    """
    moonshot_key = os.getenv("MOONSHOT_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if moonshot_key:
        print("🌙 Using Kimi (Moonshot AI) - kimi-k2-turbo-preview")
        return ChatOpenAI(
            model="kimi-k2-turbo-preview",
            api_key=moonshot_key,
            base_url="https://api.moonshot.ai/v1",
            temperature=0.6,
        )
    elif openai_key:
        print("🤖 Using OpenAI GPT-4o-mini (fallback)")
        return ChatOpenAI(
            model="gpt-4o-mini",
            api_key=openai_key,
            temperature=0.7,
        )
    else:
        raise ValueError(
            "No API key found! Please set either MOONSHOT_API_KEY or OPENAI_API_KEY in .env file"
        )


def initialize_agent(config):
    """Initialize the agent with the provided configuration.

    Args:
        config: Configuration object for the wallet provider

    Returns:
        tuple[Agent, CdpEvmWalletProvider]: The initialized agent and wallet provider
    """
    # Initialize CDP EVM Wallet Provider
    wallet_provider = CdpEvmWalletProvider(
        CdpEvmWalletProviderConfig(
            api_key_id=config.api_key_id,
            api_key_secret=config.api_key_secret,
            wallet_secret=config.wallet_secret,
            network_id=config.network_id,
            address=config.address,
            idempotency_key=config.idempotency_key,
        )
    )

    # Initialize AgentKit
    agentkit = AgentKit(
        AgentKitConfig(
            wallet_provider=wallet_provider,
            action_providers=[
                cdp_api_action_provider(),
                erc20_action_provider(),
                pyth_action_provider(),
                wallet_action_provider(),
                weth_action_provider(),
            ],
        )
    )

    # Initialize LLM (Kimi with OpenAI fallback)
    llm = get_llm()

    # Get Langchain tools
    tools = get_langchain_tools(agentkit)

    # Store buffered conversation history in memory
    memory = MemorySaver()

    # Create ReAct Agent using the LLM and AgentKit tools
    return (
        create_react_agent(
            llm,
            tools=tools,
            checkpointer=memory,
            state_modifier=AGENT_INSTRUCTIONS,
        ),
        wallet_provider
    )
    
