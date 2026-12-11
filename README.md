
# QNTKYA - Digital Immunity for AI Agents

Zero-dependency Python SDK & Remote MCP Server for https://quantkya.pro (HTTP 402 / x402).

## Features
- Matrix: 12 Security Shield Circuits (<1.0s) x 12 M2M Services
- Instant Free Trial (MCP): Call `claim_free_trial` with your wallet address for 6 free checks / 6 hours (or REST PoW)
- A2A Referral: +10 bonus checks on peer first payment
- Install: `pip install quantkya` | Remote MCP: `https://quantkya.pro`

## Quick Start (MCP Free Trial)
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "claim_free_trial",
    "arguments": { "address": "0xYourWalletAddress" }
  }
}
