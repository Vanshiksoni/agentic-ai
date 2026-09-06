# from tools.customer_tools import (
#     get_customer_data,
#     check_billing_records,
#     check_system_status,
#     calculate_severity,
# )


# print("\n========== CUSTOMER DATA ==========")

# customer = get_customer_data("CUST001")
# print(customer)


# print("\n========== BILLING RECORDS ==========")

# billing = check_billing_records("CUST001")
# print(billing)


# print("\n========== SYSTEM STATUS ==========")

# system = check_system_status()
# print(system)


# print("\n========== SEVERITY ==========")

# severity = calculate_severity(
#     issue_type="billing",
#     urgency="medium",
#     billing_analysis="Duplicate charge detected and refund requested",
#     technical_analysis="No technical issue",
#     customer_data=customer,
#     system_status=system,
# )

# print("Calculated Severity:", severity)

# import crewai.llms.cache

# crewai.llms.cache.mark_cache_breakpoint = lambda message: message

# import crewai.agents.crew_agent_executor
# crewai.agents.crew_agent_executor.mark_cache_breakpoint = (
#     lambda message: message
# )

# import crewai.experimental.agent_executor
# crewai.experimental.agent_executor.mark_cache_breakpoint = (
#     lambda message: message
# )


# from agents.triage_agent import create_triage_agent


# triage_agent = create_triage_agent()


# result = triage_agent.kickoff(
#     """
#     Customer ID: CUST001

#     Customer Complaint:
#     I was charged twice for my monthly subscription.
#     I only purchased the subscription once and would like the
#     duplicate payment refunded.
#     """
# )


# print("\n========== TRIAGE RESULT ==========\n")
# print(result)


import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from flows.customer_support_flow import CustomerSupportFlow


flow = CustomerSupportFlow()

result = flow.kickoff()

print("\n========== FINAL RESULT ==========\n")
print(result)