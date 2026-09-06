from crewai.flow.flow import Flow, start, listen, router, and_, or_
from pydantic import BaseModel

from agents.triage_agent import create_triage_agent
from agents.billing_agent import create_billing_agent
from agents.technical_agent import create_technical_agent
from agents.resolution_agent import create_resolution_agent
from agents.report_agent import create_report_agent

from tools.customer_tools import (
    get_customer_data,
    check_billing_records,
    check_system_status,
    calculate_severity,
)


class CustomerSupportState(BaseModel):
    customer_id: str = ""
    complaint: str = ""

    triage_result: str = ""
    billing_analysis: str = ""
    technical_analysis: str = ""

    customer_data: dict | None = None
    billing_records: list = []
    system_status: dict | None = None

    severity: str = ""
    route: str = ""

    resolution: str = ""
    final_report: str = ""


class CustomerSupportFlow(Flow[CustomerSupportState]):

    @start()
    def initialize_case(self):
        print("\n========== INITIALIZING CASE ==========")

        self.state.customer_id = "CUST001"
        self.state.complaint = """
        I was charged twice for my monthly subscription.
        I only purchased the subscription once and would like the
        duplicate payment refunded.
        """

        return self.state.complaint

    @listen(initialize_case)
    def triage_complaint(self, complaint):
        print("\n========== TRIAGE ==========")

        triage_agent = create_triage_agent()

        result = triage_agent.kickoff(complaint)

        self.state.triage_result = str(result)

        print("\nTriage Result:")
        print(self.state.triage_result)

        return self.state.triage_result

    @listen(triage_complaint)
    def perform_deterministic_validation(self, triage_result):
        print("\n========== DETERMINISTIC VALIDATION ==========")

        self.state.customer_data = get_customer_data(
            self.state.customer_id
        )

        self.state.billing_records = check_billing_records(
            self.state.customer_id
        )

        self.state.system_status = check_system_status()

        print("\nCustomer Data:")
        print(self.state.customer_data)

        print("\nBilling Records:")
        print(self.state.billing_records)

        print("\nSystem Status:")
        print(self.state.system_status)

        return {
            "customer_data": self.state.customer_data,
            "billing_records": self.state.billing_records,
            "system_status": self.state.system_status,
        }

    @listen(triage_complaint)
    def analyze_billing(self, triage_result):
        print("\n========== BILLING ANALYSIS ==========")

        billing_agent = create_billing_agent()

        billing_prompt = f"""
        Customer ID: {self.state.customer_id}

        Customer Complaint:
        {self.state.complaint}

        Triage Result:
        {triage_result}

        Analyze the billing issue.
        Determine whether there is a duplicate charge or refund situation.

        Do not invent billing information.
        """

        result = billing_agent.kickoff(billing_prompt)

        self.state.billing_analysis = str(result)

        print("\nBilling Analysis:")
        print(self.state.billing_analysis)

        return self.state.billing_analysis

    @listen(perform_deterministic_validation)
    def analyze_technical(self, validation_result):
        print("\n========== TECHNICAL ANALYSIS ==========")

        technical_agent = create_technical_agent()

        technical_prompt = f"""
        Customer ID: {self.state.customer_id}

        Customer Complaint:
        {self.state.complaint}

        Triage Result:
        {self.state.triage_result}

        System Status:
        {self.state.system_status}

        Analyze whether there is any technical or
        account-access issue.

        Do not invent technical problems.
        """

        result = technical_agent.kickoff(technical_prompt)

        self.state.technical_analysis = str(result)

        print("\nTechnical Analysis:")
        print(self.state.technical_analysis)

        return self.state.technical_analysis

    @listen(and_(analyze_billing, analyze_technical))
    def calculate_case_severity(self, results):
        print("\n========== SEVERITY CALCULATION ==========")

        severity = calculate_severity(
            issue_type="billing",
            urgency="high",
            billing_analysis=self.state.billing_analysis,
            technical_analysis=self.state.technical_analysis,
            customer_data=self.state.customer_data,
            system_status=self.state.system_status,
        )

        self.state.severity = severity

        print("Calculated Severity:", severity)

        return severity

    @router(calculate_case_severity)
    def route_case(self, severity):
        print("\n========== ROUTING ==========")

        if severity == "HIGH":
            self.state.route = "escalate"
            print("Route: ESCALATE")
            return "escalate"

        elif severity == "MEDIUM":
            self.state.route = "auto_resolve"
            print("Route: AUTO-RESOLVE")
            return "auto_resolve"

        else:
            self.state.route = "request_information"
            print("Route: REQUEST MORE INFORMATION")
            return "request_information"

    @listen("escalate")
    def escalate_case(self):
        print("\n========== ESCALATION ==========")

        resolution_agent = create_resolution_agent()

        prompt = f"""
        Customer ID: {self.state.customer_id}

        Customer Complaint:
        {self.state.complaint}

        Triage:
        {self.state.triage_result}

        Billing Analysis:
        {self.state.billing_analysis}

        Technical Analysis:
        {self.state.technical_analysis}

        Severity:
        {self.state.severity}

        Route:
        ESCALATE

        Recommend the appropriate customer resolution.
        """

        result = resolution_agent.kickoff(prompt)

        self.state.resolution = str(result)

        return self.state.resolution

    @listen("auto_resolve")
    def auto_resolve_case(self):
        print("\n========== AUTO RESOLUTION ==========")

        resolution_agent = create_resolution_agent()

        prompt = f"""
        Customer ID: {self.state.customer_id}

        Customer Complaint:
        {self.state.complaint}

        Triage:
        {self.state.triage_result}

        Billing Analysis:
        {self.state.billing_analysis}

        Technical Analysis:
        {self.state.technical_analysis}

        Severity:
        {self.state.severity}

        Route:
        AUTO-RESOLVE

        Recommend the appropriate customer resolution.
        """

        result = resolution_agent.kickoff(prompt)

        self.state.resolution = str(result)

        return self.state.resolution

    @listen("request_information")
    def request_more_information(self):
        print("\n========== REQUEST MORE INFORMATION ==========")

        self.state.resolution = (
            "Additional customer information is required "
            "before the case can be resolved."
        )

        return self.state.resolution

    @listen(or_(escalate_case, auto_resolve_case, request_more_information))
    def generate_final_report(self, resolution):
        print("\n========== FINAL REPORT ==========")

        report_agent = create_report_agent()

        prompt = f"""
        Generate a final customer-support resolution report.

        Customer ID:
        {self.state.customer_id}

        Customer Complaint:
        {self.state.complaint}

        Triage Result:
        {self.state.triage_result}

        Billing Analysis:
        {self.state.billing_analysis}

        Technical Analysis:
        {self.state.technical_analysis}

        Severity:
        {self.state.severity}

        Route:
        {self.state.route}

        Resolution:
        {resolution}

        Customer Data:
        {self.state.customer_data}

        Billing Records:
        {self.state.billing_records}

        System Status:
        {self.state.system_status}

        Produce a clear and professional final report.
        """

        result = report_agent.kickoff(prompt)

        self.state.final_report = str(result)

        print("\n========== FINAL CUSTOMER SUPPORT REPORT ==========\n")
        print(self.state.final_report)

        return self.state.final_report