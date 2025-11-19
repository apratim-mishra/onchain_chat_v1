#!/usr/bin/env python3
"""
Test script to verify API keys are properly configured.
Run this before starting the agent to ensure everything is set up correctly.
"""

import os
from dotenv import load_dotenv

def test_api_keys():
    """Test if API keys are properly loaded from .env file."""
    load_dotenv()
    
    print("=" * 60)
    print("🔑 API Key Configuration Test")
    print("=" * 60)
    
    # Check CDP credentials
    print("\n📦 CDP (Coinbase Developer Platform) Credentials:")
    cdp_key_id = os.getenv("CDP_API_KEY_ID")
    cdp_secret = os.getenv("CDP_API_KEY_SECRET")
    cdp_wallet = os.getenv("CDP_WALLET_SECRET")
    
    if cdp_key_id:
        print(f"  ✅ CDP_API_KEY_ID: {cdp_key_id[:10]}...{cdp_key_id[-4:] if len(cdp_key_id) > 14 else ''}")
    else:
        print("  ❌ CDP_API_KEY_ID: NOT FOUND")
    
    if cdp_secret:
        print(f"  ✅ CDP_API_KEY_SECRET: {cdp_secret[:10]}...****")
    else:
        print("  ❌ CDP_API_KEY_SECRET: NOT FOUND")
    
    if cdp_wallet:
        print(f"  ✅ CDP_WALLET_SECRET: {cdp_wallet[:10]}...****")
    else:
        print("  ❌ CDP_WALLET_SECRET: NOT FOUND")
    
    # Check LLM API keys
    print("\n🤖 LLM API Keys:")
    moonshot_key = os.getenv("MOONSHOT_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if moonshot_key:
        print(f"  ✅ MOONSHOT_API_KEY: {moonshot_key[:10]}...****")
        print("     → Kimi (kimi-k2-turbo-preview) will be used")
    else:
        print("  ⚠️  MOONSHOT_API_KEY: NOT FOUND")
    
    if openai_key:
        print(f"  ✅ OPENAI_API_KEY: {openai_key[:10]}...****")
        if moonshot_key:
            print("     → OpenAI (gpt-4o-mini) available as fallback")
        else:
            print("     → OpenAI (gpt-4o-mini) will be used")
    else:
        print("  ⚠️  OPENAI_API_KEY: NOT FOUND")
    
    # Check network configuration
    print("\n🌐 Network Configuration:")
    network_id = os.getenv("NETWORK_ID", "base-sepolia")
    print(f"  📍 NETWORK_ID: {network_id}")
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Configuration Summary:")
    print("=" * 60)
    
    cdp_ready = all([cdp_key_id, cdp_secret, cdp_wallet])
    llm_ready = moonshot_key or openai_key
    
    if cdp_ready:
        print("  ✅ CDP credentials: READY")
    else:
        print("  ❌ CDP credentials: INCOMPLETE")
        print("     Please add CDP_API_KEY_ID, CDP_API_KEY_SECRET, and CDP_WALLET_SECRET to .env")
    
    if llm_ready:
        print("  ✅ LLM API key: READY")
        if moonshot_key:
            print("     Primary: 🌙 Kimi (Moonshot AI)")
        if openai_key:
            if moonshot_key:
                print("     Fallback: 🤖 OpenAI")
            else:
                print("     Using: 🤖 OpenAI")
    else:
        print("  ❌ LLM API key: MISSING")
        print("     Please add MOONSHOT_API_KEY or OPENAI_API_KEY to .env")
    
    print("\n" + "=" * 60)
    
    if cdp_ready and llm_ready:
        print("✅ All configurations are ready!")
        print("   Run: poetry run python chatbot.py")
        return True
    else:
        print("❌ Configuration incomplete. Please fix the issues above.")
        return False

if __name__ == "__main__":
    success = test_api_keys()
    exit(0 if success else 1)

