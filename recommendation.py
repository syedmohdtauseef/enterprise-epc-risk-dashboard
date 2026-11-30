def get_recommendations(risk):
    if risk == "High":
        return [
            "Expedite procurement packages",
            "Conduct daily progress reviews",
            "Increase manpower availability",
            "Escalate vendor delivery issues",
            "Close outstanding RFIs",
            "Implement recovery schedule"
        ]

    elif risk == "Medium":
        return [
            "Monitor procurement status",
            "Improve resource utilization",
            "Review engineering deliverables"
        ]

    else:
        return [
            "Maintain current execution strategy"
        ]