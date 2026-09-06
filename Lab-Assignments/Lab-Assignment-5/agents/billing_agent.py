from crewai import Agent
from llm_config import llm


def create_billing_agent():
    return Agent(
        role="Billing and Payment Specialist",

        goal=(
            "Analyze billing and payment-related customer issues, "
            "identify duplicate charges or refund situations, "
            "and provide a clear billing analysis."
        ),

        backstory=(
            "You are a billing support specialist with expertise in "
            "subscriptions, payments, refunds, duplicate charges, and "
            "transaction problems. You analyze the available billing "
            "information carefully and never invent transaction details."
        ),

        llm=llm,
        verbose=True,
    )