# Onchain Agent Powered by AgentKit

This is a Python chatbot project that integrates [AgentKit](https://github.com/coinbase/agentkit) to provide AI-driven interactions with on-chain capabilities.

**🌙 Now with Kimi (Moonshot AI) support!** Uses Kimi as primary LLM with OpenAI as fallback.

## Features

- Dual LLM support with intelligent fallback (Kimi primary, OpenAI fallback)
- On-chain interactions through Coinbase Developer Platform
- Support for multiple blockchain networks
- Wallet management and transaction capabilities
- ERC20 token interactions
- Pyth price feed integration

## Prerequisites

Before using this project, ensure you have the following installed:

- **Python** (3.10 - 3.12) – [Download here](https://www.python.org/downloads/)
- **Poetry** (latest version) – [Installation guide](https://python-poetry.org/docs/#installation)

## Getting Started

1. Clone this repository:
   git clone https://github.com/apratim-mishra/onchain_chat_v1.git
   cd onchain_chat_v12. Install dependencies:
   poetry install3. Configure your environment variables:
   cp .env.example .env

# Edit .env with your API keys4. Run the chatbot:

poetry run python chatbot.py## Configuration

### Environment Variables

Your `.env` file should contain:

# CDP Credentials (Required)

CDP_API_KEY_ID=your_cdp_key_id
CDP_API_KEY_SECRET=your_cdp_secret
CDP_WALLET_SECRET=your_wallet_secret

# LLM API Keys (At least one required)

MOONSHOT_API_KEY=your_kimi_api_key_here # Primary - Kimi AI
OPENAI_API_KEY=your_openai_key_here # Fallback - OpenAI

# Network (Optional)

NETWORK_ID=base-sepolia### LLM Configuration

The agent automatically selects the LLM based on available API keys:

1. **Primary**: Kimi (kimi-k2-turbo-preview) via Moonshot AI
2. **Fallback**: OpenAI GPT-4o-mini

## Usage

The agent supports two modes:

- **Chat Mode**: Interactive conversation with the agent
- **Autonomous Mode**: Agent operates independently at specified intervals

## Learn More

- [Learn more about CDP](https://docs.cdp.coinbase.com/)
- [Learn more about AgentKit](https://docs.cdp.coinbase.com/agentkit/docs/welcome)
- [Kimi AI Documentation](https://platform.moonshot.cn/docs)

## Contributing

Interested in contributing? Follow the contribution guide:

- [Contribution Guide](https://github.com/coinbase/agentkit/blob/main/CONTRIBUTING.md)
- Join the discussion on [Discord](https://discord.gg/CDP)
