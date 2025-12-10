from backend.agent.scheduling_agent import SchedulingAgent

def test_faq_retrieval():
    agent = SchedulingAgent()
    resp = agent.handle_message('What insurance do you accept?')
    assert 'insurance' in resp['reply'].lower()

def test_booking_prompt():
    agent = SchedulingAgent()
    resp = agent.handle_message('I want to book an appointment')
    assert 'what date' in resp['reply'].lower()
