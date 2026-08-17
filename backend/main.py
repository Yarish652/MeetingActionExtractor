from extractor import extract_meeting_data


notes = """Meeting Notes:
    Discussed project timeline and milestones.
    John to prepare a detailed project plan by next week.
    Sarah to review the budget and provide feedback. 
    Discussed potential risks and mitigation strategies.
    Team to conduct a risk assessment and report findings.
    Akash will review authentication by Friday.
    Yarish will finish frontend by Sunday.
    The onboarding redesign was approved."""

result = extract_meeting_data(notes)
print(result)








