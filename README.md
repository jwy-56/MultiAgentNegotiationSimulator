
# Multi-Agent Negotiation Simulator

## Project Overview

A Python-based negotiation simulator that models interactions between a buyer and a seller.

The program simulates a negotiation process in which both agents adjust their offers based on their own price limits.

Each agent has private pricing information and cannot directly access the other agent's reservation price.

## Features

- Random initialization of buyer and seller prices
- Independent decision-making for buyer and seller
- Random offer adjustments
- Private price limits
- Deal detection and negotiation outcomes
- Extra negotiation attempts
- Negotiation history tracking
- Maximum round limit

## Project Structure

MultiAgentNegotiationSimulator/
- main.py
- agents.py
- negotiation.py
- README.md

## Negotiation Rules

- The buyer increases the offer by a random amount between 1 and 8.
- The seller decreases the offer by a random amount between 1 and 8.
- The buyer cannot exceed the maximum price.
- The seller cannot offer less than the minimum acceptable price.
- A deal is reached when the buyer's offer is equal to or higher than the seller's offer.
- The seller's current offer becomes the final deal price.
- The negotiation ends when a deal is reached or a failure condition is triggered.
